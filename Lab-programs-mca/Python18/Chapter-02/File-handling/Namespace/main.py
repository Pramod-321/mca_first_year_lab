# import os
# import sys

# # Automatically finds the exact folder where main.py is located
# base_dir = os.path.dirname(os.path.abspath(__file__))#• A variable (just a text string) that Python
# #automatically fills in with the location of your .py file when you run it.


# sys.path.append(os.path.join(base_dir, "workspace", "Project1"))
# sys.path.append(os.path.join(base_dir, "workspace", "Project2"))

# # Import from 'shared', NOT 'workspace'
# from shared import module1, module2

# module1.hello()
# module2.hello()

import sys

# Simply tell Python the two folder names to look inside
sys.path.append("workspace/Project1")
sys.path.append("workspace/Project2")

from shared import module1, module2

module1.hello()
module2.hello()

