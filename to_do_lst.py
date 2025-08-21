'''HERE IS MY SIMPLE TO DO LIST APP'''

main_list = []

#Choising the action in the app
def user_choice():
    while True:
        action = input("Type your preference: ")
        try: 
            int_act = int(action)
            if 1 <= int_act <= 4: 
                return int_act
            else:
                print("Type a Valid Choice Number (1,2,3,4)")
                continue
        except:
            print("Type a Valid Choice Number (1,2,3,4)")

#checking the list and prints the content
def check():
    if not main_list:
        print("To Do List is Empty!")
    else:
        for i in range(len(main_list)):
            print(i+1, main_list[i])

#adding new task entries
def add():
    new_addition = input("Add Your New Task: ")
    main_list.append(new_addition)

#deleting unwanted entries
def delete():
    while True:
        del_task = input("Type The Number of The Task You Want To Delete: ")
        try: 
            int_del_task = int(del_task)
            if int_del_task in range(len(main_list)+1):
                del main_list[int_del_task-1]
                break
            else:
                print("Print an Existing Task Number")
                continue
        except:
            print("Type a Valid Number Choice!")

#main loop through which you can decide what do you want to do in the app
def main():

    while True:
        print("Welcome to The To-Do Starting Page!")
        print("You can type the number of the action you want to use!")
        print("1. Check My To-Do List")
        print("2. Add to My To-Do List")
        print("3. Delete From My To-Do List")
        print("4. Exit App")
        action = user_choice()

        if action == 1:
            check()
        elif action == 2:
            add()
        elif action == 3:
            delete()
        else:
            print("See You Next Time!")
            break

main()   