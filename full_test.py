import os
from time import sleep
from phoenix6 import hardware, CANBus, controls, unmanaged, configs

# Permitir que el sistema NO-FRC mueva componentes
os.environ["CTR_TARGET"] = "Hardware"

# Crear motores
id_shooter = 16
id_capucha = 6

shooter = hardware.TalonFX(id_shooter, "can0")
capucha = hardware.TalonFX(id_capucha, "can0")

# Aplicar configuración en blanco para pruebas, verificar si es necesario o se puede re-usar una existente
config = configs.TalonFXConfiguration()
shooter.configurator.apply(config)
capucha.configurator.apply(config)

# Definir posiciones objetivo de los motores, en revoluciones
shooter_start = shooter.get_position().value
shooter_target = shooter_start - 10

capucha_start = capucha.get_position().value
capucha_target = capucha_start + 0.6

# Levantar capucha
while (current_pos := capucha.get_position().value) < capucha_target:
    unmanaged.feed_enable(0.1) # Habilita el motor por 0.1 segundos
    capucha.set_control(controls.DutyCycleOut(0.035))
    sleep(0.05)
# Frena el motor
unmanaged.feed_enable(0.1)
capucha.set_control(controls.NeutralOut())
sleep(0.5)

# Acelerar el shooter
while (current_pos := shooter.get_position().value) > shooter_target:
    unmanaged.feed_enable(0.1) # Habilita el motor por 0.1 segundos
    status = shooter.set_control(controls.DutyCycleOut(-0.1))
    print("position error:", shooter_target - current_pos)
    print("Status", status.name,"-", status.value)
    print("Enabled:", shooter.get_device_enable().value,"\n")
    sleep(0.05)

# Frena el motor
shooter.set_control(controls.DutyCycleOut(0))
sleep(0.5)

# Bajar capucha
while (current_pos := capucha.get_position().value) > capucha_start:
    unmanaged.feed_enable(0.1) # Habilita el motor por 0.1 segundos
    capucha.set_control(controls.DutyCycleOut(-0.035))
    sleep(0.05)

# Frena el motor
unmanaged.feed_enable(0.1)
capucha.set_control(controls.NeutralOut())

print("Listo!")
