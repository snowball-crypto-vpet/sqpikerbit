def on_button_pressed_a():
    global Pas
    Pas = 1
    basic.show_leds("""
        # # # . .
        # # . # .
        . . . . #
        # # # . #
        # # # # #
        """)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

# th

def on_button_pressed_ab():
    global Pas
    Pas = 2
    basic.show_icon(IconNames.TARGET)
    basic.clear_screen()
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    global Pas
    Pas = 0
    basic.show_icon(IconNames.HEART)
    basic.clear_screen()
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_pressed():
    datalogger.delete_log(datalogger.DeleteType.FAST)
    basic.show_icon(IconNames.NO)
    basic.clear_screen()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

Pas = 0
Pas = 0
datalogger.set_column_titles("Heart Rate", "Muscles")

def on_forever():
    if Pas == 1:
        # 3333
        spikerbit.start_muscle_recording()
        datalogger.log(datalogger.create_cv("Muscles", Math.round(spikerbit.muscle_power_signal())))
        basic.pause(100)
        serial.write_line("" + str(Math.round(spikerbit.muscle_power_signal())))
    elif Pas == 0:
        # urt
        spikerbit.start_heart_recording()
        datalogger.log(datalogger.create_cv("Heart Rate", Math.round(spikerbit.heart_rate())))
        basic.pause(100)
        serial.write_line("" + str(Math.round(spikerbit.heart_rate())))
    else:
        spikerbit.start_heart_recording()
        spikerbit.start_muscle_recording()
        datalogger.log(datalogger.create_cv("Heart Rate", Math.round(spikerbit.heart_rate())),
            datalogger.create_cv("Muscles", Math.round(spikerbit.muscle_power_signal())))
        basic.pause(100)
        serial.write_line("" + str(Math.round(spikerbit.heart_rate())))
        serial.write_line("" + str(Math.round(spikerbit.muscle_power_signal())))
basic.forever(on_forever)
