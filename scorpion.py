from PySide6 import QtWidgets
from maya import OpenMayaUI as om
from shiboken6 import wrapInstance, isValid
import maya.cmds as cmds


def getMainWindow():
    main_window = om.MQtUtil.mainWindow()
    return wrapInstance(int(main_window), QtWidgets.QWidget)


class GUI(QtWidgets.QDialog):
    jointsList = ['troch', 'femur', 'tibia', 'tarsus', 'coxa']

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Quick Functions')
        self.resize(200, 100)

        self.button_hello = QtWidgets.QPushButton('Say Hello')
        self.button_hierarchy = QtWidgets.QPushButton('Select Hierarchy')
        self.button_axis = QtWidgets.QPushButton('Display Axis')
        self.button_match_trans = QtWidgets.QPushButton('Match Transformations')
        self.button_align_axis = QtWidgets.QPushButton('Align Translational Axis')
        self.button_group = QtWidgets.QPushButton('Create Group')
        self.button_fk_ctrl = QtWidgets.QPushButton('Create FK Controls')
        self.button_ik_ctrl = QtWidgets.QPushButton('Create IK Controls')

        self.button_hello.clicked.connect(self.say_hello)
        self.button_hierarchy.clicked.connect(self.selectHierarchy)
        self.button_axis.clicked.connect(self.displayLocalAxis)
        self.button_match_trans.clicked.connect(self.matchAllTransform)
        self.button_align_axis.clicked.connect(self.alignTransAxis)
        self.button_group.clicked.connect(self.createGroup)
        self.button_fk_ctrl.clicked.connect(self.createFKControls)
        self.button_ik_ctrl.clicked.connect(self.createIKControls)

        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(self.button_hello)
        layout.addWidget(self.button_hierarchy)
        layout.addWidget(self.button_axis)
        layout.addWidget(self.button_match_trans)
        layout.addWidget(self.button_align_axis)
        layout.addWidget(self.button_group)
        layout.addWidget(self.button_fk_ctrl)
        layout.addWidget(self.button_ik_ctrl)

    def say_hello(self):
        print('Hello!')

    def displayLocalAxis(self):  # Display local orientation axis

        selection = cmds.ls(sl=True)
        for i in selection:
            if not cmds.getAttr(i + '.displayLocalAxis'):
                cmds.setAttr(i + '.displayLocalAxis', 1)
            else:
                cmds.setAttr(i + '.displayLocalAxis', 0)

    def selectHierarchy(self):
        cmds.select(hi=True)  # Select hierarchy of the selected joint

    def matchAllTransform(self):
        x = cmds.ls(sl=True)
        cmds.matchTransform(x[0], x[1], pos=True, piv=True, rot=True)

    def alignTransAxis(self):  # Aligning translation axis', in case they have been rotated, for the thumb for example
        x = cmds.ls(sl=True)
        for i in x:
            cmds.joint(i, edit=True, zso=True)

    def createGroup(self):
        name = cmds.ls(sl=True)[0]
        cmds.select(deselect=True)
        cmds.group(empty=True, name=name + '_offset')

    def createFKControls(self):
        # Select joint chain
        cmds.select(hi=True)
        joints = cmds.ls(sl=True)
        cmds.select(d=True)

        groupList = []
        ctrlList = []

        for each in joints:
            group = cmds.group(empty=True, name=each + '_offset')
            groupList.append(group)

            cmds.matchTransform(group, each, pos=True, piv=True, rot=True)
            control = cmds.circle(name=each + '_ctrl', nr=[0, 1, 0], r=10)
            ctrlList.append(control)

            cmds.matchTransform(control, each, pos=True, piv=True, rot=True)
            cmds.parentConstraint(control, each, name=each + '_PC')
            cmds.select(d=True)
            cmds.parent(control, group)

        cmds.select(d=True)

        for group, ctrl in zip(groupList[1:], ctrlList):
            cmds.parent(group, ctrl)

    def createIKControls(self):
        cmds.select(hi=True)
        joints = cmds.ls(sl=True)
        name = joints[0] + '_ctrl'
        offset_name = name + '_offset'

        ctrl = cmds.circle(n=name, r=10, nr=[0, 1, 0])
        group = cmds.group(empty=True, name=offset_name)
        cmds.matchTransform(group, joints[-1], pos=True, piv=True, rot=True)
        cmds.matchTransform(ctrl, joints[-1], pos=True, piv=True, rot=True)

        handle = cmds.ikHandle(name=joints[0] + '_handle', startJoint=joints[0], endEffector=joints[-1],
                               sol='ikRPsolver')  # Create IK handle

        cmds.select(d=True)
        cmds.parent(ctrl, group)
        cmds.select(d=True)
        cmds.parent(handle[0], ctrl[0])


try:
    myGUI.close()
except:
    pass

myGUI = GUI(parent=getMainWindow())
myGUI.show()
