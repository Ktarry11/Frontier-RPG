"""Every tier 1 raid boss (bar the Chorus of Nine) and leviathan against a party in real gear at item level 69 and 75.

    PYTHONPATH=. python3 tools/sim_raid_bosses.py [fights] [stamina to add to each non-tank piece that has none]
"""
import sys,random,zlib,statistics as st,collections; sys.path[:0]=['.','tools']
import sim_endgame as SE, raid_gear as RG, importlib
V=SE.V
from world.creature_manager import CreatureManager
from entities.loot_generator import LootGenerator
from world.difficulty import apply_health
from entities.character import Character
cm,gen=CreatureManager(),LootGenerator()
STA=int(sys.argv[2]) if len(sys.argv)>2 else 0
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
F=[('Gallery Zero',['Overseer Sannoreth']),('Gallery Zero',['The Counterpart']),('Gallery Zero',['The Hinge']),
('The Sunless Call',['Tidewarden Ssarath']),('The Sunless Call',['The Drowning Hand']),('The Sunless Call',['High Tidecaller Ysandra']),('The Sunless Call',['Shadow of Tethys']),
('U',['Skarnvald, the Gate-Thane']),('U',["Skald-Chief Vey'thrar"]),('U',['The Foundry Sentinel']),('U',['Calyx, the Living Crucible']),('U',['Corvane the Grafted','Isselt the Grafted','Brannoc the Grafted']),('U',['Lancer Prime Kaedris']),('U',['Forgemaster Ilvane Ostra']),('U',['Thrundvar, the Engine That Hungers']),
('L',['Grandmother Coil']),('L',['The Pale Shark']),('L',['The Lure']),('L',['The Trench Ghost']),('L',['The Walking Hill']),('L',['The Bell Mother']),('L',['The Boiling Fist'])]
Z={'U':'The Underforge of the First House'}
hits={}
o=Character.take_damage
def td(self,a,*x,**k):
    b=self.current_health; r=o(self,a,*x,**k); hits.setdefault(id(self),[]).append(b-max(0,self.current_health)); return r
Character.take_damage=td
for z,foe in F:
    row=[]
    for cap in(69,75):
        R=[]
        for rep in range(N):
            random.seed(zlib.crc32(f'{foe[0]}{cap}{rep}'.encode())); V.BUFFS,V.CONSUMABLES=True,True
            with V.quiet():
                ch=[RG.make(s,r,cap,gen) for r,s in SE.PARTY]
                for c,(r,s) in zip(ch,SE.PARTY): SE.enchant_all(c,r)
                if STA:
                    for c,(r,s) in zip(ch,SE.PARTY):
                        if r!='tank':
                            for it in (c.equipment.slots or {}).values():
                                if it is not None and not (it.primary_stats or {}).get('stamina'): it.primary_stats['stamina']=round(STA*(1.06**(cap-69)))
                            c._recalculate_derived_stats(); c.current_health=c.health
                roles={id(c):r for c,(r,_s) in zip(ch,SE.PARTY)}
                fs=[]
                for n in foe:
                    m=cm.spawn_creature(n,level=60); m.location_type='open' if z=='L' else 'cave'; m.spawn_zone=Z.get(z,z); apply_health(m); fs.append(m)
            for i,c in enumerate(ch): c.name=f'{c.name}#{i}'
            hits.clear(); hp=[c.health for c in ch]
            try: w=V.fight(ch,roles,fs)
            except Exception as e: R.append((0,9,0,hp,0,0)); print(foe,e); continue
            tk=max(hits.get(id(ch[0]),[0]) or [0]); ot=max([max(hits.get(id(c),[0]) or [0]) for c in ch[1:]])
            R.append((bool(w[0]),w[1],w[2],hp,tk,ot,sum(f.max_health for f in fs)))
        row.append(f"{cap}: {sum(r[0] for r in R)}/{N} dead {st.mean(r[1] for r in R):.1f} acts/member {st.mean(r[2] for r in R)/5:4.0f} | maxhit tank {max(r[4] for r in R):5.0f} other {max(r[5] for r in R):5.0f}")
    print(f"{foe[0][:26]:27s}hp {R[-1][6]:7.0f}  "+'   '.join(row),flush=True)
print('party hp',R[-1][3])
