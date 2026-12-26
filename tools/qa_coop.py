"""Co-op QA (coop/session.py): the link, presence and chat, with real sockets on this machine.

  1. a host and two joiners see each other: name, look, zone and tile, both ways and through the host
  2. chat reaches everyone, in the order it was said, and over-long or blank lines are cut or dropped
  3. a joiner leaving is noticed by everyone; the host leaving tells every joiner
  4. ten is the most: the eleventh is turned away with "full"
  5. a game of another protocol version is turned away
  6. the chat box takes the keys while it's open (typing never walks you) and lets key releases through
  and a chat flood is cut off at the host, so it never reaches anyone else
"""
import os
import socket
import sys
import time

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FAILS = []


def check(ok, msg):
    if not ok:
        FAILS.append(msg)


def me(name, zone, x, y, busy=None):
    return {"name": name, "level": 30, "cls": "Warrior", "race": "orc", "gender": "male", "variant": 3,
            "zone": zone, "x": x, "y": y, "f": "down", "busy": busy}


def main():
    from coop.session import Session, MAX_PLAYERS, PROTOCOL
    port = 47311
    H, A, B = Session(), Session(), Session()
    A._name, B._name = "Ann", "Bo"

    def run(sec, extra=()):
        end = time.monotonic() + sec
        while time.monotonic() < end:
            H.tick(0.02, me("Host", "Orgrimmar", 10, 10))
            A.tick(0.02, me("Ann", "Orgrimmar", 12, 11))
            B.tick(0.02, me("Bo", "Durotar", 5, 5, busy="in battle"))
            for s in extra:
                s.tick(0.02, me(s._name, "Durotar", 1, 1))
            time.sleep(0.02)

    check(H.host(port=port, bind="127.0.0.1") is None, "couldn't host")
    A.join(f"127.0.0.1:{port}")
    run(0.8)
    B.join(f"127.0.0.1:{port}")
    run(1.2)
    # 1
    seen = {p.name: (p.zone, p.x, p.y, p.busy) for p in A.peers.values()}
    check(seen.get("Host") == ("Orgrimmar", 10, 10, None), f"Ann sees the host as {seen.get('Host')}")
    check(seen.get("Bo") == ("Durotar", 5, 5, "in battle"), f"Ann sees Bo as {seen.get('Bo')} (through the host)")
    check({p.name for p in H.peers.values()} == {"Ann", "Bo"}, "the host doesn't see both")
    check([p.name for p in H.peers_in("Orgrimmar")] == ["Ann"], "peers_in picks the wrong people")
    check(all(p.race == "orc" and p.variant == 3 for p in B.peers.values()), "looks didn't arrive")
    # 2
    A.say("hey there")
    run(0.3)
    H.say("welcome in")
    B.say("   ")
    A.say("x" * 500)
    run(0.6)
    said = [(n, t) for _w, n, t, k in B.chat if k == "say"]
    check(said[:2] == [("Ann", "hey there"), ("Host", "welcome in")], f"Bo's chat reads {said[:2]}")
    check(len(said) == 3 and len(said[2][1]) == 200, "a long line wasn't cut to 200, or a blank one was sent")
    # flood control: a burst past the limit never reaches anyone else
    for j in range(40):
        A.say(f"spam {j}")
    run(0.8)
    spam = [t for _w, n, t, k in B.chat if k == "say" and t.startswith("spam")]
    from coop.session import CHAT_BURST
    check(len(spam) <= CHAT_BURST, f"Bo got {len(spam)} lines of a flood, the limit is {CHAT_BURST}")
    # 3
    A.stop()
    run(0.6)
    check({p.name for p in B.peers.values()} == {"Host"}, "Bo still sees Ann after she left")
    check({p.name for p in H.peers.values()} == {"Bo"}, "the host still sees Ann")
    # 4
    extra = [Session() for _ in range(MAX_PLAYERS)]
    for i, s in enumerate(extra):
        s._name = f"P{i}"
        s.join(f"127.0.0.1:{port}")
    run(2.0, extra)
    check(H.count == MAX_PLAYERS, f"the host holds {H.count}, the cap is {MAX_PLAYERS}")
    turned = [s for s in extra if "full" in s.status]
    check(len(turned) == 2, f"{len(turned)} turned away, wanted 2 (ten already playing)")
    for s in extra:
        s.stop(quiet=True)
    run(0.5)
    # 5
    raw = socket.create_connection(("127.0.0.1", port))
    raw.sendall(b'{"t":"hello","v":%d,"id":"old","name":"Old"}\n' % (PROTOCOL + 99))
    raw.settimeout(0.05)
    got = b""
    end = time.monotonic() + 3
    while b"\n" not in got and time.monotonic() < end:
        run(0.05)                               # the host answers on its own frames
        try:
            chunk = raw.recv(4096)
            if not chunk:
                break
            got += chunk
        except socket.timeout:
            pass
    raw.close()
    check(b"refused" in got, "a different protocol version wasn't turned away")
    run(0.3)
    # a friend on another update still gets in, and both sides are told (26 Dec 2026)
    late = Session()
    late._name, late._build = "Late", lambda: ["0123456789", "2026-01-01"]
    late.join(f"127.0.0.1:{port}")
    run(1.0, [late])
    check(any("Late's game is a different version" in c[2] for c in H.chat), "the host wasn't told that a friend's on another update")
    check(late.mode == "client", "a friend on another update was kept out")
    late.stop(quiet=True)
    run(0.3)
    # host leaving
    H.stop()
    time.sleep(0.4)
    B.tick(0.02)
    check(B.mode == "off" and "lost touch with the host" in B.status, f"Bo didn't notice the host leave: {B.mode} / {B.status}")

    # 6
    import pygame
    pygame.init()
    pygame.display.set_mode((320, 200))
    from ui.coop_overlay import ChatBox
    H2 = Session()
    import coop.session as cs
    cs._SESSION = H2
    H2.host(port=port + 1, bind="127.0.0.1")
    box = ChatBox()
    check(box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=0)) and box.open,
          "Enter didn't open the chat")
    check(box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w, mod=0)), "the map got a key while typing")
    check(box.handle_event(pygame.event.Event(pygame.TEXTINPUT, text="hi")) and box.text == "hi", "typing went nowhere")
    check(not box.handle_event(pygame.event.Event(pygame.KEYUP, key=pygame.K_w, mod=0)),
          "a key release was swallowed (a held key would stick)")
    box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=0))
    check(not box.open and any(t == "hi" for _w, _n, t, k in H2.chat if k == "say"), "Enter didn't send and close")
    H2.stop(quiet=True)
    cs._SESSION = None
    off = ChatBox()
    check(not off.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=0)),
          "Enter opened chat with nobody to talk to")

    if FAILS:
        print(f"co-op QA: {len(FAILS)} problem(s)")
        for f in FAILS:
            print("  - " + f)
        return 1
    print(f"co-op QA OK: presence and looks both ways and through the host, chat in order and trimmed, leaving "
          f"noticed both ways, {MAX_PLAYERS} at most, other versions refused, the chat box keeps its keys")
    return 0


if __name__ == "__main__":
    sys.exit(main())
