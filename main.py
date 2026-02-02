from pyscript import document

def Operation(event):
    n1 = float(document.getElementById("n1").value)
    n2 = float(document.getElementById("n2").value)

    average = (n1 + n2) / 2

    if average >=75 and average <=100:
        score = "Passed!"
        print("Passed!")
    
    elif average <=74:
        score = "Failed:<"
        print("Failed")
        
    else:
        score = "enter a valid score."
        print("enter score")

    document.getElementById("result").innerText = (f"The average score is: {average}\n{score}")
