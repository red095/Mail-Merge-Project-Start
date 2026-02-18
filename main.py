with open("./Input/Letters/starting_letter.txt", "r") as starting_letter:

    letter=starting_letter.readlines()
txt=letter[0]
with  open("./Input/Names/invited_names.txt", "r") as names:
    list_names=names.readlines()
for name in list_names:
    replace_names=txt.replace("[name]", name.strip())
    letter[0]=replace_names
    ready_to_send="".join(letter)
    with open(f"./Output/ReadyToSend/letter_for_{name.strip()}", "w") as f:
        f.write(ready_to_send)



