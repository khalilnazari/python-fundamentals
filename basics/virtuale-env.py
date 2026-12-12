"""
A virtual environment in Python is an isolated environment on your computer, where you can run and test your Python projects.

It allows you to manage project-specific dependencies without interfering with other projects or the original Python installation.

Think of a virtual environment as a separate container for each Python project. Each container:
- Has its own Python interpreter
- Has its own set of installed packages
- Is isolated from other virtual environments
- Can have different versions of the same package

Using virtual environments is important because:
- It prevents package version conflicts between projects
- Makes projects more portable and reproducible
- Keeps your system Python installation clean
- Allows testing with different Python versions
"""


# setup and use venv : https://www.w3schools.com/python/python_virtualenv.asp

# How to create venv? 
'''
1. create your project folder 
mkdir project-root-directory # could be any name 
cd to the project-root-directory 

2. run 
python -m venv .venv 

You'll see .venv is created and below content inside it 
Include
Lib
Scripts
.gitignore
pyvenv.cfg 


3. Activate the venv 
inside the project-root-directory, run: 
source .venv/bin/activate # check the directory 

4. Install any package (optional)
pip install camelcase 

the packages will be added under lib/python3.14/site-packages
'''


# check which venv is runing 
'''
echo $VIRTUAL_ENV 

to deactivate, run below in project-root-dirctory 
deactivate 
'''


# package management 
'''

How to Share Dependencies Properly

Instead of tracking the virtual environment folder itself, track a lightweight list of your packages so others can recreate the environment on their own machines:
1. Add the folder to .gitignore: Include common names so Git ignores the directory.text
.venv/
venv/
Use code with caution.

2. Export your packages: Generate a requirements.txt file while your environment is active.bash
pip freeze > requirements.txt
Use code with caution.

3. Commit requirements.txt: Push this small text file to Git so anyone cloning the project can run pip install -r requirements.txt inside their own fresh virtual environment.

'''