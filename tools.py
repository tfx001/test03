card_list=[]#名片列表用以存储名片

def shownemu():##文档菜单说明
    print("*"*50)
    print("1.创建名片\n2.显示全部名片\n3.查询名片\n4.修改名片\n0.退出系统")
    print("*"*50)





def createcard():
    print("请输入名片信息")
    name = input("请输入姓名")
    phone = int(input("请输入联系电话"))
    location = input("请输入居住地址")
    job = input("请输入工作职位")
    aa = {"姓名": name,
          "电话": phone,
          "地址": location,
          "工作": job}  # 用字典来整合信息
    #添加名片
    card_list.append(aa)
    print("添加成功：%s"%name)




def showall():
    if len(card_list) == 0:
        print("滚")
        return
    else:
        print("*"*50)
        for bb in ["姓名","电话","地址","工作"]:
                print(bb,end="\t\t")
        print(" ")
        print("*"*50)
        for aa in card_list:
            print("%s\t\t%s\t\t%s\t\t%s"%(aa["姓名"],aa["电话"],aa["地址"],aa["工作"]))





def searchcard():
    find_name=input("你要查谁？")
    for aa in card_list:
        if aa["姓名"]==find_name:
            print("*" * 50)
            for bb in ["姓名", "电话", "地址", "工作"]:
                print(bb, end="\t\t")
            print(" ")
            print("%s\t\t%s\t\t%s\t\t%s" % (aa["姓名"], aa["电话"], aa["地址"], aa["工作"]))
            print("*" * 50)
            return  ##如果查询到了就不会执行else

    else:
        print("滚")





def altercard()  :
    numaction=int(input("1.修改\n2.删除\n0.返回主菜单"))
    if numaction==1:
        find_name=input("你要修改谁？")
        for aa in card_list:
            if aa["姓名"]==find_name:
                print("请输入名片信息")
                aa["姓名"]=find_name
                aa["电话"]=int(input("请输入联系电话"))
                aa["地址"]=input("请输入居住地址")
                aa["工作"]=input("请输入工作职位") # 用字典来整合信息
                return   ##如果查询到了就不会执行else
        else:
            print("滚")

    elif numaction==2:
        find_name = input("你要删除谁？")
        for aa in card_list:
            if aa["姓名"]==find_name:
                card_list.remove(aa)
    elif numaction==0:
        return