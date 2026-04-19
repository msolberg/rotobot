def one_eighty():
    motobit.set_motor_speed(Motor.LEFT, MotorDirection.FORWARD, 100)
    motobit.set_motor_speed(Motor.RIGHT, MotorDirection.REVERSE, 100)
    basic.pause(500)
    motobit.set_motor_speed(Motor.LEFT, MotorDirection.FORWARD, 0)
    motobit.set_motor_speed(Motor.RIGHT, MotorDirection.FORWARD, 0)

def move_forward():
    motobit.set_motor_speed(Motor.LEFT, MotorDirection.FORWARD, 100)
    motobit.set_motor_speed(Motor.RIGHT, MotorDirection.FORWARD, 100)
    basic.show_leds("""
        . # . # .
        . . . . .
        . # . # .
        . . # . .
        . . . . .
        """)
    basic.pause(2000)
    motobit.set_motor_speed(Motor.LEFT, MotorDirection.FORWARD, 0)
    motobit.set_motor_speed(Motor.RIGHT, MotorDirection.FORWARD, 0)
    basic.show_leds("""
        . # . # .
        . . . . .
        . . . . .
        . # # # .
        . . . . .
        """)

motobit.enable(MotorPower.ON)
motobit.invert(Motor.LEFT, True)

def on_forever():
    move_forward()
    one_eighty()
    basic.pause(670)
    basic.show_leds("""
        . . . . .
        . # . # .
        . . . . .
        # # . # #
        . . # . .
        """)
basic.forever(on_forever)
