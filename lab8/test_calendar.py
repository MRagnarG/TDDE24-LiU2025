from cal_ui import *
create("Mal")
create("River")
create("Jayne")
show_calendars()

book("Jayne", 20, "sep", "12:00", "14:00", "Rob train")
book("Jayne", 20, "sep", "13:00", "15:00", "Overlap test")
book("Jayne", 20, "sep", "15:00", "16:00", "Escape with loot")

show("Jayne", 20, "sep")

save("mina_kalendrar")
