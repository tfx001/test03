import tools
while True:
    #TODO标签

    tools.shownemu()
    action=int(input("请选择功能"))
    print("您选择的操作是%d"%action)
    if action==0:
        break
    elif action==1:
        tools.createcard()
    elif action==2:
        tools.showall()
    elif action==3:
        tools.searchcard()
    elif action==4:
        tools.altercard()
    else:
        print("输入错误，尼玛")