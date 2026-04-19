function one_eighty () {
    motobit.setMotorSpeed(Motor.Left, MotorDirection.Forward, 100)
    motobit.setMotorSpeed(Motor.Right, MotorDirection.Reverse, 100)
    basic.pause(500)
    motobit.setMotorSpeed(Motor.Left, MotorDirection.Forward, 0)
    motobit.setMotorSpeed(Motor.Right, MotorDirection.Forward, 0)
}
function move_forward () {
    motobit.setMotorSpeed(Motor.Left, MotorDirection.Forward, 100)
    motobit.setMotorSpeed(Motor.Right, MotorDirection.Forward, 100)
    basic.showLeds(`
        . # . # .
        . . . . .
        . # . # .
        . . # . .
        . . . . .
        `)
    basic.pause(2000)
    motobit.setMotorSpeed(Motor.Left, MotorDirection.Forward, 0)
    motobit.setMotorSpeed(Motor.Right, MotorDirection.Forward, 0)
    basic.showLeds(`
        . # . # .
        . . . . .
        . . . . .
        . # # # .
        . . . . .
        `)
}
motobit.enable(MotorPower.On)
motobit.invert(Motor.Left, true)
basic.forever(function () {
    move_forward()
    one_eighty()
    basic.pause(670)
    basic.showLeds(`
        . . . . .
        . # . # .
        . . . . .
        # # . # #
        . . # . .
        `)
})
