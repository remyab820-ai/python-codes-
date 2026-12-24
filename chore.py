total_chores = 4
original_count= total_chores
print(f"you have{original_count} chores to finish today!\n")
completed_count= 0
chores_num = 1
while chores_num <= total_chores:
     if chores_num == 1: next_chores = "make your bed"
     elif chores_num == 2: next_chores ="feed the pet"
     elif chores_num == 3: next_chores= "take out the trash"
     else: next_chores = "wash the dishes"
     answer = input(f"have you finished:{next_chores}? (yes/no):")
     if answer == "yes":
          completed_count += 1
          chores_num += 1
          print("great job! chores completed.")
     else: 
          print("okay,finish it and check again!")
     print("chores remaining:", total_chores - completed_count)
     print()
     print("=====ALL THE CHORES COMPLETED!=====")
     print("great work finishing your entire checklist today!\n")
     print("now let's safely peek at an infinte loop....")
     test_value = 0
     safety_counter = 0
     while test_value <= 0:
          print("this condition never changes , so this would run forever!")
          safety_counter += 1
          if safety_counter == 3:
             print("(stopping here on purpose - a rea infinte loop never stops on its own!)")
             break
     print("\n==== CHORES CHECKLIST SUMMARY ====")
     print("chores assigned today:",original_count)
     print("chores completed :", completed_count)
     print("chores reamaining:", total_chores - completed_count)
     print("============================================")
