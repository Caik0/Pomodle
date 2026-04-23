import subprocess

def play_sound(path):
    subprocess.Popen(
        ["ffplay", "-nodisp", "-autoexit", path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )