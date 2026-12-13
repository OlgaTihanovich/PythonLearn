import warrior as wr

war1 = wr.Ork()
war1.discribe()
war2 = wr.Hobbit()
war2.add(8)
war2.discribe()
print(wr.figth(war1,war2))
print()

war1 = wr.Elf()
war1.discribe()
war2 = wr.Dwarf()
war2.discribe()
print(wr.figth(war1,war2))
print()

war1 = wr.Elf()
war1.discribe()
war2 = wr.Ork()
war2.discribe()
print(wr.figth(war1,war2))
print()

war1 = wr.Elf()
war1.discribe()
war2 = wr.Dragon()
war2.discribe()
print(wr.figth(war1,war2))
print()

war1 = wr.Hobbit()
war1.discribe()
war2 = wr.Dwarf()
war2.discribe()
print(wr.figth(war1,war2))
print()

army1 = wr.Army()
army1.add_members(wr.Elf(),1)
army1.add_members(wr.Dwarf(),2)
army1.add_members(wr.Hobbit(),3)
print("army1:")
for mem in army1.members:
    print(mem.discribe(),sep ='\n')

army2 = wr.Army()
army2.add_members(wr.Dragon(),1)
army2.add_members(wr.Ork(),4)

print("army2")
for mem in army2.members:
    print(mem.discribe(),sep ='\n')