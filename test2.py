# Select locators to spawn joints from, then execute

import maya.cmds as cmds

legsList = cmds.ls(sl=True)
cmds.select(d=True)
positions = []
for each in legsList:
    position = cmds.pointPosition(each)
    positions.append(position)

print(positions)


def createJoints(chain=None):
    if chain == None:
        for leg, position in zip(legsList, positions):
            cmds.delete(leg)
            cmds.joint(name=leg, p=position)

        cmds.select(d=True)
    elif chain is 'FK':
        for leg, position in zip(legsList, positions):

            name1 = leg + '_FK'
            cmds.joint(name=name1, p=position)
        cmds.select(d=True)
    elif chain is 'IK':
        for leg, position in zip(legsList, positions):

            name1 = leg + '_IK'
            cmds.joint(name=name1, p=position)
        cmds.select(d=True)


createJoints()
createJoints('FK')
createJoints('IK')
