import os
import platform
import shutil
import subprocess

print("Successfully handed off to Python installer!")

# Fix 1: Properly access environment variables
# XDG_CURRENT_DESKTOP might be missing on some systems, use .get()
WM = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()

def set_global_config(var_name, path):
    file_path = f"/etc/profile.d/{var_name.lower()}.sh"
    content = f'export {var_name}="{os.path.abspath(path)}"\n'
    # Use sudo to write to /etc
    subprocess.run(['sudo', 'tee', file_path], input=content.encode(), check=True, capture_output=True)
    subprocess.run(['sudo', 'chmod', '644', file_path], check=True)

def run_as_sudo():
    # Validates sudo access
    return subprocess.call(['sudo', '-v']) == 0

def sudo_execute(func, *args):
    if run_as_sudo():
        func(*args)
    else:
        print("Unable to get sudo permissions... exiting...")
        exit(1)

def isValid(path, flder=False):
    expanded_path = os.path.expanduser(path)
    if flder:
        return os.path.isdir(expanded_path)
    return os.path.isfile(expanded_path)

def get_package_manager():
    if platform.system() == 'FreeBSD':
        return "pkg install"
    
    if platform.system() == 'Linux':
        info = {}
        if os.path.exists("/etc/os-release"):
            with open("/etc/os-release") as f:
                for line in f:
                    if "=" in line:
                        k, v = line.rstrip().split("=", 1)
                        info[k] = v.strip('"')

        dist_id = info.get("ID", "").lower()
        managers = {
            "ubuntu": "apt install -y",
            "debian": "apt install -y",
            "linuxmint": "apt install -y",
            "fedora": "dnf install -y",
            "alpine": "apk add",
            "arch": "pacman -S --noconfirm"
        }
        return managers.get(dist_id)
    return None

# Fix 2: Check for Sway correctly
is_sway = "sway" in WM
pkg_mgr = get_package_manager()

if not is_sway:
    print(f"'{WM}' is not supported. Log out and start Sway.")
    exit(1)

# Check for SwayFX specifically via swaymsg
if os.system("swaymsg 'shadows enable' > /dev/null 2>&1") != 0:
    if pkg_mgr:
        print(f"SwayFX not detected. Install it: sudo {pkg_mgr} swayfx")
    else:
        print("SwayFX not detected and unsupported distro.")
    exit(1)

def cinput(prompt, default, isdir=True):
    while True:
        display_def = f"[Default: {default}]" if default else ""
        path = input(f"{prompt} {display_def}: ").strip()
        
        if not path:
            if default: return os.path.expanduser(default)
            print("No path entered and no default available.")
            continue
            
        if not isValid(path, isdir):
            print(f"Invalid {'folder' if isdir else 'file'} path.")
            continue
        return os.path.expanduser(path)

def oinput(prompt, responses={"yes": True, "no": False}):
    while True:
        answer = input(f"{prompt} ({'/'.join(responses.keys())}): ").lower().strip()
        if answer in responses:
            return responses[answer]
        print("Invalid option.")

def main_install(change_global, config_path):
    if change_global:
        set_global_config("XDG_CONFIG_HOME", config_path)
    
    # Fix 3: shutil.move requires (src, dst)
    if os.path.exists("config"):
        for folder in os.listdir("config"):
            src = os.path.join("config", folder)
            dst = os.path.join(config_path, folder)
            shutil.copy(src, dst)
            print(f"Moved {folder} to {config_path}")

    # Fix 4: Properly expand user for home directory moves
    bg_src = "Misc/Images/BG.png"
    if os.path.exists(bg_src):
        shutil.copy(bg_src, os.path.expanduser("~/BG.png"))

# EXECUTION
banner = " ---- "
print(f"{banner}Config Start{banner}")

# Default config path
defconfig = "~/.config"
configP = cinput("Target config folder", defconfig, isdir=True)
change_glob = oinput("Change global config folder via /etc/profile.d?")

sudo_execute(main_install, change_glob, configP)
print("Installation Complete!")
