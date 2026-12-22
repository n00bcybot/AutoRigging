import maya.cmds as cmds

jointsList = ['l_troch', 'l_femur', 'l_tibia', 'l_tarsus']

for joint in jointsList:
    cmds.spaceLocator(name=joint)