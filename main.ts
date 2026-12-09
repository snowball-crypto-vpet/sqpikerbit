input.onButtonPressed(Button.A, function () {
    Pas = 1
    basic.showLeds(`
        # # # . .
        # # . # .
        . . . . #
        # # # . #
        # # # # #
        `)
    basic.clearScreen()
})
// th
input.onButtonPressed(Button.AB, function () {
    Pas = 2
    basic.showIcon(IconNames.Target)
    basic.clearScreen()
})
input.onButtonPressed(Button.B, function () {
    Pas = 0
    basic.showIcon(IconNames.Heart)
    basic.clearScreen()
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    datalogger.deleteLog(datalogger.DeleteType.Fast)
    basic.showIcon(IconNames.No)
    basic.clearScreen()
})
let Pas = 0
Pas = 0
datalogger.setColumnTitles(
"Heart Rate",
"Muscles"
)
basic.forever(function () {
    if (Pas == 1) {
        // 3333
        spikerbit.startMuscleRecording()
        datalogger.log(datalogger.createCV("Muscles", Math.round(spikerbit.musclePowerSignal())))
        serial.writeLine("" + Math.round(spikerbit.musclePowerSignal()))
        basic.pause(100)
    } else if (Pas == 0) {
        // urt
        spikerbit.startHeartRecording()
        datalogger.log(datalogger.createCV("Heart Rate", Math.round(spikerbit.heartRate())))
        serial.writeLine("" + Math.round(spikerbit.heartRate()))
        basic.pause(100)
    } else {
        spikerbit.startHeartRecording()
        spikerbit.startMuscleRecording()
        datalogger.log(
        datalogger.createCV("Heart Rate", Math.round(spikerbit.heartRate())),
        datalogger.createCV("Muscles", Math.round(spikerbit.musclePowerSignal()))
        )
        serial.writeLine("" + Math.round(spikerbit.heartRate()))
        serial.writeLine("" + Math.round(spikerbit.musclePowerSignal()))
        basic.pause(100)
    }
})
