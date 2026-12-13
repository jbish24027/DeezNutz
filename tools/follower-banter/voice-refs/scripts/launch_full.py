"""Windowless launcher for run_full.py (run with pythonw.exe). A console-attached run died on a window-CLOSE event
(Intel Fortran runtime handler from the numpy/scipy stack), so this has no console and logs to D:\\BANTER VOICE."""
import os, sys, time, runpy
os.environ["FOR_DISABLE_CONSOLE_CTRL_HANDLER"] = "1"

# Windows 11 throttles windowless processes onto efficiency cores (EcoQoS): ~4 s/line instead of ~1.3. Opt out.
import ctypes
from ctypes import wintypes


class _PPT(ctypes.Structure):
    _fields_ = [("Version", wintypes.ULONG), ("ControlMask", wintypes.ULONG), ("StateMask", wintypes.ULONG)]


_k = ctypes.WinDLL("kernel32", use_last_error=True)
_k.GetCurrentProcess.restype = wintypes.HANDLE
_k.SetProcessInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
_k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_h = _k.GetCurrentProcess()
_s = _PPT(1, 0x1 | 0x4, 0)   # EXECUTION_SPEED | IGNORE_TIMER_RESOLUTION, state off = not throttled
_ok1 = _k.SetProcessInformation(_h, 4, ctypes.byref(_s), ctypes.sizeof(_s))   # 4 = ProcessPowerThrottling
_ok2 = _k.SetPriorityClass(_h, 0x8000)   # ABOVE_NORMAL
S = os.path.dirname(os.path.abspath(__file__))
ts = time.strftime("%Y%m%d-%H%M") + "-%d" % os.getpid()   # pid: two parallel workers can start in the same minute
sys.stdout = open(r"D:\BANTER VOICE\run-%s.log" % ts, "a", encoding="utf-8", buffering=1)
sys.stderr = open(r"D:\BANTER VOICE\run-errors-%s.log" % ts, "a", encoding="utf-8", buffering=1)
print("throttling off:", bool(_ok1), "above-normal priority:", bool(_ok2), "err", ctypes.get_last_error(), flush=True)
sys.argv = [os.path.join(S, "run_full.py")] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
