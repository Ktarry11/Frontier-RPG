"""Co-op groups: up to five players who fight together (ui/coop_group.py draws them).

Kyle's answers (claude/coop_design.md): "we can do our own shit but group up"; up to 5 real players in a fight, the
rest of the five filled with recruits split evenly; the group leader's dungeon; no PvP. Any number of groups among
the ten players in a game.

THE HOST KEEPS THE GROUPS. The game everyone joined is already the hub every message passes through, so it holds the
one true list: every invite, accept, leave, kick and promote is a request to the host, which checks it, changes
the list and sends the whole list to everyone. Nobody's game ever has to merge two different ideas of who's in
which group. When someone drops, the host takes them out; a leader who drops hands the lead to the next member who
joined.

An invite waits for an answer for INVITE_FOR seconds. You can be in one group at a time; accepting an invite while
you're in a group moves you.
"""
import itertools
import time

MAX_GROUP = 5
INVITE_FOR = 60.0
#: LOOT RULES (Kyle, 19 Dec 2026: "Allow loot rules to be set. Like green,blue, purple etc. So not every white item is
#: rolled for."). The leader picks the lowest quality that goes to Need/Greed; gear under it goes round the group in
#: turn instead (coop/rolls.py). Grey gear is never rolled for.
LOOT_RULES = (("common", "Everything"), ("uncommon", "Green and up"), ("rare", "Blue and up"),
              ("epic", "Purple and up"))
LOOT_DEFAULT = "uncommon"
_ids = itertools.count(1)


class Groups:
    def __init__(self, session):
        self.co = session
        self.groups = {}          # gid -> {"leader": pid, "members": [pid, ...]}   (on the host: the true list)
        self.invites = {}         # invitee pid -> {"from": pid, "gid": gid or None, "at": when}
        self.asked = None         # (inviter pid, inviter name): an invite waiting for OUR answer
        self.note = None          # the last thing to tell the player ("Jess joined the group.")
        self.rev = 0              # bumped on every change (the group frames redraw their names)
        self._was = None          # our group as last heard, to say what changed
        session.handlers["g_req"] = self._on_req
        session.handlers["g_state"] = self._on_state
        session.handlers["g_note"] = self._on_note
        session.on_lost.append(self._on_lost)
        session.on_peer.append(self._on_peer)

    def tick(self):
        """Once a frame: out of co-op there are no groups."""
        if not self.co.connected and (self.groups or self.asked or self.invites or self._was):
            self.groups, self.invites, self.asked, self._was = {}, {}, None, None
            self.rev += 1

    def _on_peer(self, p):
        if self.co.mode == "host" and self.groups:
            self.co.send_to(p.id, {"t": "g_state", "groups": {gid: dict(g) for gid, g in self.groups.items()},
                                   "invites": {}, "event": None})

    # ------------------------------------------------------------------ asking (any game)
    def _request(self, op, **args):
        co = self.co
        if not co.connected:
            return "Groups only work in co-op. Host or join a game first."
        if co.mode == "host":
            return self._host_op(co.id, op, args)
        if not co.host_id or not co.send_to(co.host_id, dict(args, t="g_req", op=op)):
            return "The host isn't answering."
        return None

    def invite(self, peer):
        g = self.mine()
        if g and peer.id in g["members"]:
            return f"{peer.name} is already in your group."
        if g and len(g["members"]) >= MAX_GROUP:
            return f"A group can hold up to {MAX_GROUP} players."
        if g and g["leader"] != self.co.id:
            return "Only the group leader can invite."
        return self._request("invite", who=peer.id) or f"You invited {peer.name}."

    def answer(self, yes):
        if self.asked is None:
            return None
        self.asked = None
        return self._request("accept" if yes else "decline")

    def leave(self):
        return self._request("leave")

    def kick(self, peer):
        return self._request("kick", who=peer.id)

    def set_loot(self, rule):
        """The leader's loot rule: the lowest quality rolled for (see LOOT_RULES)."""
        if not self.is_leader():
            return "Only the group leader sets the loot rule."
        return self._request("loot", who=rule)

    def loot_rule(self):
        g = self.mine()
        return (g or {}).get("loot") or LOOT_DEFAULT

    def promote(self, peer):
        return self._request("promote", who=peer.id)

    # ------------------------------------------------------------------ what we know (any game)
    def mine(self, pid=None):
        """The group with pid (default: us) in it, or None."""
        if not self.co.connected:
            return None
        pid = pid or self.co.id
        return next((dict(g, gid=gid) for gid, g in self.groups.items() if pid in g["members"]), None)

    def leader(self):
        g = self.mine()
        return g["leader"] if g else None

    def is_leader(self):
        g = self.mine()
        return bool(g) and g["leader"] == self.co.id

    def mates(self):
        """The peers in our group (not us), in the order they joined."""
        g = self.mine()
        if not g:
            return []
        return [self.co.peers[pid] for pid in g["members"] if pid != self.co.id and pid in self.co.peers]

    def name_of(self, pid):
        if pid == self.co.id:
            return self.co._name or "You"
        p = self.co.peers.get(pid)
        return p.name if p else "Someone"

    # ------------------------------------------------------------------ the host's list
    def _on_req(self, peer, msg):
        if self.co.mode != "host":
            return
        why = self._host_op(peer.id, str(msg.get("op") or ""), {"who": msg.get("who")})
        if why:
            self.co.send_to(peer.id, {"t": "g_note", "text": why})

    def _group_of(self, pid):
        return next((gid for gid, g in self.groups.items() if pid in g["members"]), None)

    def _take_out(self, pid):
        gid = self._group_of(pid)
        if gid is None:
            return None
        g = self.groups[gid]
        g["members"].remove(pid)
        if len(g["members"]) < 2:
            del self.groups[gid]                 # a group of one is no group
        elif g["leader"] == pid:
            g["leader"] = g["members"][0]
        return gid

    def _host_op(self, pid, op, args):
        """Do a request on the host's list. A line for the asker when it can't be done, else None."""
        now = time.monotonic()
        self.invites = {k: v for k, v in self.invites.items() if now - v["at"] < INVITE_FOR and
                        (k in self.co.peers or k == self.co.id) and (v["from"] in self.co.peers or
                                                                    v["from"] == self.co.id)}
        known = set(self.co.peers) | {self.co.id}
        who = args.get("who")
        gid = self._group_of(pid)
        g = self.groups.get(gid) if gid else None
        if op == "invite":
            if who not in known or who == pid:
                return "They aren't in this game."
            if g and who in g["members"]:
                return f"{self.name_of(who)} is already in your group."
            if g and g["leader"] != pid:
                return "Only the group leader can invite."
            if g and len(g["members"]) >= MAX_GROUP:
                return f"A group can hold up to {MAX_GROUP} players."
            if who in self.invites:
                return f"{self.name_of(who)} is already answering an invite."
            self.invites[who] = {"from": pid, "gid": gid, "at": now}
            self._send_state(f"invite:{who}")
            return None
        if op in ("accept", "decline"):
            inv = self.invites.pop(pid, None)
            if inv is None:
                return "That invite has run out."
            inviter = inv["from"]
            if op == "decline":
                self._tell(inviter, f"{self.name_of(pid)} declined your invite.")
                self._send_state()
                return None
            tgid = self._group_of(inviter)
            if tgid is None:
                tgid = f"g{next(_ids)}"
                self._take_out(inviter)
                self.groups[tgid] = {"leader": inviter, "members": [inviter], "loot": LOOT_DEFAULT}
            tg = self.groups[tgid]
            if len(tg["members"]) >= MAX_GROUP:
                self._send_state()
                return "That group is full now."
            if pid not in tg["members"]:
                self._take_out(pid)
                tg = self.groups.get(tgid)
                if tg is None:                       # taking us out emptied it (we were its only other member)
                    tgid = f"g{next(_ids)}"
                    tg = self.groups[tgid] = {"leader": inviter, "members": [inviter], "loot": LOOT_DEFAULT}
                tg["members"].append(pid)
            self._send_state(f"joined:{pid}:{tgid}")
            return None
        if g is None:
            return "You aren't in a group."
        if op == "leave":
            self._take_out(pid)
            self._send_state(f"left:{pid}:{gid}")
            return None
        if op == "loot":
            if g["leader"] != pid:
                return "Only the group leader sets the loot rule."
            rule = str(args.get("who") or "")
            if rule not in dict(LOOT_RULES):
                return "That isn't a loot rule."
            g["loot"] = rule
            self._send_state(f"loot:{rule}:{gid}")
            return None
        if op in ("kick", "promote"):
            if g["leader"] != pid:
                return "Only the group leader can do that."
            if who not in g["members"] or who == pid:
                return "They aren't in your group."
            if op == "kick":
                self._take_out(who)
                self._tell(who, "You were removed from the group.")
                self._send_state(f"kick:{who}:{gid}")
            else:
                g["leader"] = who
                self._send_state(f"lead:{who}:{gid}")
            return None
        return "That can't be done."

    def _tell(self, pid, text):
        if pid == self.co.id:
            self._on_note(None, {"text": text})
        else:
            self.co.send_to(pid, {"t": "g_note", "text": text})

    def _send_state(self, event=None):
        state = {"t": "g_state", "groups": {gid: {"leader": g["leader"], "members": list(g["members"]),
                                                  "loot": g.get("loot") or LOOT_DEFAULT}
                                            for gid, g in self.groups.items()},
                 "invites": {k: {"from": v["from"]} for k, v in self.invites.items()}, "event": event}
        self.co.send_all(state)
        self._apply(state)

    def _on_lost(self, pid):
        if self.co.mode != "host":
            return
        self.invites.pop(pid, None)
        self.invites = {k: v for k, v in self.invites.items() if v["from"] != pid}
        gid = self._take_out(pid)
        if gid is not None:
            self._send_state(f"left:{pid}:{gid}")
        else:
            self._send_state()

    # ------------------------------------------------------------------ hearing the list (every game)
    def _on_state(self, peer, msg):
        if self.co.mode == "host":
            return                                   # the host's own list is the true one
        if self.co.host_id and peer.id != self.co.host_id:
            return                                   # only the host speaks for the groups
        self._apply(msg)

    def _apply(self, msg):
        before = self._was
        groups = {}
        for gid, g in (msg.get("groups") or {}).items():
            if isinstance(g, dict) and isinstance(g.get("members"), list):
                members = [str(m) for m in g["members"]][:MAX_GROUP]
                leader = str(g.get("leader") or (members[0] if members else ""))
                loot = g.get("loot") if g.get("loot") in dict(LOOT_RULES) else LOOT_DEFAULT
                if len(members) >= 2 and leader in members:
                    groups[str(gid)] = {"leader": leader, "members": members, "loot": loot}
        self.groups = groups
        inv = (msg.get("invites") or {}).get(self.co.id)
        if isinstance(inv, dict) and inv.get("from"):
            if self.asked is None or self.asked[0] != inv["from"]:
                self.asked = (inv["from"], self.name_of(inv["from"]))
        else:
            self.asked = None
        self.rev += 1
        ev = str(msg.get("event") or "")
        after = self.mine()
        if ev.startswith("joined:"):
            _e, pid, gid = (ev.split(":") + ["", ""])[:3]
            if after and after["gid"] == gid:
                self._say("You joined the group." if pid == self.co.id else f"{self.name_of(pid)} joined the group.")
        elif ev.startswith("left:"):
            _e, pid, gid = (ev.split(":") + ["", ""])[:3]
            if pid == self.co.id:
                self._say("You left the group." if before else None)
            elif (before and before["gid"] == gid) or (after and after["gid"] == gid):
                self._say(f"{self.name_of(pid)} left the group." if after else "The group broke up.")
        elif ev.startswith("lead:"):
            _e, pid, gid = (ev.split(":") + ["", ""])[:3]
            if after and after["gid"] == gid:
                self._say("You lead the group now." if pid == self.co.id else
                          f"{self.name_of(pid)} leads the group now.")
        elif ev.startswith("loot:"):
            _e, rule, gid = (ev.split(":") + ["", ""])[:3]
            if after and after["gid"] == gid:
                said = {"common": "every piece of gear goes to Need/Greed",
                        "uncommon": "green gear and better goes to Need/Greed",
                        "rare": "blue gear and better goes to Need/Greed",
                        "epic": "purple gear and better goes to Need/Greed"}.get(rule, rule)
                lead = "You" if after["leader"] == self.co.id else self.name_of(after["leader"])
                rest = "" if rule == "common" else ", and the rest goes round the group in turn"
                self._say(f"{lead} set the loot rule: {said}{rest}.")
        elif ev.startswith("kick:"):
            _e, pid, gid = (ev.split(":") + ["", ""])[:3]
            if pid != self.co.id and ((before and before["gid"] == gid) or (after and after["gid"] == gid)):
                self._say(f"{self.name_of(pid)} was removed from the group." if after else "The group broke up.")
        if before and not after and not ev.startswith(("left:", "kick:")):
            self._say("The group broke up.")
        self._was = after

    def _on_note(self, peer, msg):
        if peer is not None and self.co.host_id and peer.id != self.co.host_id and self.co.mode != "host":
            return
        self._say(str(msg.get("text") or "")[:120])

    def _say(self, text):
        if text:
            self.note = text
            self.co._system(text)
            self.co.toasts.append((text, (150, 210, 255)))


_GROUPS = None


def get_groups():
    global _GROUPS
    from coop.session import get_session
    co = get_session()
    if _GROUPS is None or _GROUPS.co is not co:
        _GROUPS = Groups(co)
    return _GROUPS
