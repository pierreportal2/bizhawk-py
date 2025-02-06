# bizhawk-py

python interface for bizhawk emulator. send inputs, read memory, take screenshots.

## setup

1. load any rom in bizhawk
2. tools > lua console
3. load `bizhawk_controller.lua`
4. now you can control from python

## usage

```python
from bizhawk_controller import BizHawkController

c = BizHawkController()
c.move_up(duration=0.5)
c.press_a()

# read memory
val = c.read_memory_u8(0xD362, "System Bus")
```

cli:
```bash
python bizhawk_cli.py move up --duration 0.5
python bizhawk_cli.py press a
python bizhawk_cli.py read 0xD362 u8 --domain "System Bus"
```

## how it works

file-based ipc. python writes commands to `bizhawk_command.txt`, lua reads them and executes. responses go to `bizhawk_status.json`.

not the fastest but reliable and simple to debug.

## memory domains

for pokemon red/blue use "System Bus" (not WRAM, addresses are too high).

## files

- `bizhawk_controller.py` - python api
- `bizhawk_controller.lua` - lua side
- `bizhawk_cli.py` - command line tool
