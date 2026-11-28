import os
from time import sleep
from phoenix6 import hardware, CANBus, controls, unmanaged, configs

#os.environ["CTR_TARGET"] = "Hardware"
#sleep(0.5)
print("CTR is", os.environ["CTR_TARGET"])

#print("Initializing can...")
#can_bus = CANBus("can0")
#print(f"Done initializing {can_bus.name}")
#status = can_bus.get_status().status
#sleep(10)
#status = can_bus.get_status().status
#print("CAN Status:", status.name,"-", status.description, "-", status.value,"\n")

#input("Press enter to create motor...")
# Find motor ID
id_shooter = 16
id_capucha = 6
# kraken = hardware.TalonFX(id, can_bus)
kraken = hardware.TalonFX(id_shooter, "can0")
capucha = hardware.TalonFX(id_capucha, "can0")
# http://localhost:1250/?action=blink&model=Talon%20FX%20vers.%20C&id=16&canbus=can0
#input("Enter when motor setup is done\n")

config = configs.TalonFXConfiguration()
status = kraken.configurator.apply(config)
capucha.configurator.apply(config)
print("config status: ", status.name," - ", status.value,"\n")

print("Moving motor")
start_pos = kraken.get_position().value
target_pos = start_pos - 10
capucha_start = capucha.get_position().value
capucha_target = capucha_start + 0.6
unmanaged.feed_enable(0.1)
kraken.set_control(controls.NeutralOut())
capucha.set_control(controls.NeutralOut())
#input("Enter to move...")
while (current_pos := capucha.get_position().value) < capucha_target:
    unmanaged.feed_enable(0.1) # Give permission to enable motors
    capucha.set_control(controls.DutyCycleOut(0.035))
    sleep(0.05)
unmanaged.feed_enable(0.1)
capucha.set_control(controls.NeutralOut())
sleep(0.5)

while (current_pos := kraken.get_position().value) > target_pos:
    unmanaged.feed_enable(0.1) # Give permission to enable motors
    status = kraken.set_control(controls.DutyCycleOut(-0.1))
    print("position error:", target_pos - current_pos)
    print("Status", status.name,"-", status.value)
    print("Enabled:", kraken.get_device_enable().value,"\n")
    sleep(0.05)
kraken.set_control(controls.DutyCycleOut(0))
sleep(0.5)

while (current_pos := capucha.get_position().value) > capucha_start:
    unmanaged.feed_enable(0.1) # Give permission to enable motors
    capucha.set_control(controls.DutyCycleOut(-0.035))
    sleep(0.05)
unmanaged.feed_enable(0.1)
capucha.set_control(controls.NeutralOut())

print("Done!!!!")
