level = int(input()) 
has_training = input() == "True" 
level_message = "None" 

if level <= 0:
    level_message = "Invalid level"
elif level <= 5:
    level_message = "Basic weapons only"
elif level <= 10:
    if has_training:
        level_message = "Access to advanced weapons granted"
    else:
        level_message = "Need weapon training first"
else:
    level_message = "Access to all weapons granted"

print(level_message)