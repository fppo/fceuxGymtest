import os
from .fceux_dll import FCEuxDLL
class Game:
    def __init__(self):
        current_path = os.path.dirname(os.path.abspath(__file__))
        rom_path = os.path.join(current_path, "MicroMages.nes")
        state_path = os.path.join(current_path, "s1.fc0")
        self._fc = FCEuxDLL(rom_path)
        self._fc.load_state(state_path)
        self._state = self._fc.save_state_lz4(0)
        self._step_count = 0
        self._save_count = 0
        self._load_count = 0
        
        UP = 0x10
        DOWN = 0x20
        LEFT = 0x40
        RIGHT = 0x80
        A = 0x01
        B = 0x02
        
        self._input_map = [
            UP,
            DOWN,
            LEFT,
            RIGHT,
            A,
            B,
            0,
            UP | A,
            DOWN | A,
            LEFT | A,
            RIGHT | A,
            UP | B,
            DOWN | B,
            LEFT | B,
            RIGHT | B,
        ]
        # mem 0x07FF
        self._mem=self._fc.read_memory()

    def reset(self):
        self._fc.load_state_lz4(self._state)
        
    def getCurrentScore(self):
        s1=self._mem[0x05F5] & 0xF + (self._mem[0x05F5]>>4)*10
        s2=self._mem[0x05FA] & 0xF + (self._mem[0x05FA]>>4)*10
        score = s2*100 + s1
        return score
    
    # 玩家相对屏幕坐标，0,0是左上角，玩家需要向上，也就是y减少
    def getPosY(self):
        return self._mem[0x0013]
    
    def getPosX(self):
        return self._mem[0x004A]
    
    def setInput(self, input_value=0, player=0):
        self._fc.set_input(player, self._input_map[input_value])

    def step(self):
        self._fc.step_frame(6)
        self._mem=self._fc.read_memory()
    
    def getScreen(self):
        return self._fc.read_screen_gray()
    
    def save(self):
        result = self._fc.save_state_lz4(0)
        return result
    
    def load(self, state):
        self._fc.load_state_lz4(state)
        
    def isGameOver(self):
        return self._mem[0x0072] == 2
