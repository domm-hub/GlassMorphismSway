#!/bin/sh

mainf(){
    echo "Handing off to Python installer..."
    python3 Misc/Scripts/installation.py
}

if command -v python3 -c "" >/dev/null 2>&1; then
    mainf
else
    echo "Python 3 is not installed. Please install Python, or install manually by running 'python3 install.py'"
fi
