from inputs import get_gamepad
import math
import threading

class XboxController(object):
    MAX_TRIG_VAL = math.pow(2, 8)
    MAX_JOY_VAL = math.pow(2, 15)

    def __init__(self):

        self.LeftJoystickY = 0
        self.LeftJoystickX = 0
        self.RightJoystickY = 0
        self.RightJoystickX = 0
        self.LeftTrigger = 0
        self.RightTrigger = 0
        self.LeftBumper = 0
        self.RightBumper = 0
        self.A = 0
        self.X = 0
        self.Y = 0
        self.B = 0
        self.LeftThumb = 0
        self.RightThumb = 0
        self.Back = 0
        self.Start = 0
        self.XDPad = 0
        self.YDPad = 0

        self._monitor_thread = threading.Thread(target=self._monitor_controller, args=())
        self._monitor_thread.daemon = True
        self._monitor_thread.start()


    def read(self):
        x1 = self.LeftJoystickX
        y1 = self.LeftJoystickY
        x2 = self.RightJoystickX
        y2 = self.RightJoystickY
        ltr = self.LeftTrigger
        rtr = self.RightTrigger
        a = self.A
        x = self.X
        y = self.Y
        b = self.B
        lth = self.LeftThumb
        rth = self.RightThumb
        xd = self.XDPad
        yd = self.YDPad
        bk = self.Back
        st = self.Start
        lb = self.LeftBumper
        rb = self.RightBumper
        data = f"|  {x1:>5.2f}  {y1:>5.2f}  | {x2:>5.2f}  {y2:>5.2f}  | {ltr:>5.2f}  {rtr:>5.2f}  | {xd:>2} {yd:>2}  "
        data += f"|  {lth}  {rth}  |  {a}  {b}  {x}  {y}  |  {st}  {bk}  |  {lb}  {rb}  |"
        return data



    def _monitor_controller(self):
        while True:
            events = get_gamepad()
            for event in events:
                if event.code == 'ABS_Y':
                    self.LeftJoystickY = event.state / XboxController.MAX_JOY_VAL
                elif event.code == 'ABS_X':
                    self.LeftJoystickX = event.state / XboxController.MAX_JOY_VAL
                elif event.code == 'ABS_RY':
                    self.RightJoystickY = event.state / XboxController.MAX_JOY_VAL
                elif event.code == 'ABS_RX':
                    self.RightJoystickX = event.state / XboxController.MAX_JOY_VAL
                elif event.code == 'ABS_Z':
                    self.LeftTrigger = event.state / XboxController.MAX_TRIG_VAL
                elif event.code == 'ABS_RZ':
                    self.RightTrigger = event.state / XboxController.MAX_TRIG_VAL
                elif event.code == 'BTN_TL':
                    self.LeftBumper = event.state
                elif event.code == 'BTN_TR':
                    self.RightBumper = event.state
                elif event.code == 'BTN_SOUTH':
                    self.A = event.state
                elif event.code == 'BTN_NORTH':
                    self.Y = event.state
                elif event.code == 'BTN_WEST':
                    self.X = event.state
                elif event.code == 'BTN_EAST':
                    self.B = event.state
                elif event.code == 'BTN_THUMBL':
                    self.LeftThumb = event.state
                elif event.code == 'BTN_THUMBR':
                    self.RightThumb = event.state
                elif event.code == 'BTN_SELECT':
                    self.Back = event.state
                elif event.code == 'BTN_START':
                    self.Start = event.state
                elif event.code == 'ABS_HAT0X':
                    self.XDPad = event.state
                elif event.code == 'ABS_HAT0Y':
                    self.YDPad = event.state


if __name__ == '__main__':
    joy = XboxController()
    print("|                      Float                     |  +/-   |                  Bool                   |")
    print("|   LJX    LJY   |  RTX    RTY   |  LTR    RTR   |  XD YD |  LJ RJ |  A  B  X  Y  |  ST BK |  LB RB |")
    print("|----------------|---------------|---------------|--------|--------|--------------|--------|--------|")
    while True:
        print(joy.read(), end="\r")
        pass