from pyscript import document, display

# to show list of classmates
class Classmate: #class
    def __init__(self, name, section, favorite_subject): #attributes
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self): #method
        return(f'Hello! I\'m {self.name} from {self.section}, and I love the subject {self.favorite_subject}!')

classmates = [
    Classmate("Sara", "Ruby", "ICT"),
    Classmate("Clara", "Ruby", "English"),
    Classmate("Natalie", "Topaz", "Science"),
    Classmate("Dan", "Emerald", "Music"),
    Classmate("Clarize", "Sapphire", "Social Studies")
]

def showList(event):
    out = document.querySelector("#output")
    for c in classmates:
        div = document.createElement("div")
        div.className = "intro"
        div.innerText = c.introduce()
        out.appendChild(div)

# to add a classmate
def addClassmate(event):
    Name = document.querySelector("#name1")
    Sec = document.querySelector("#section2")
    Fsubj = document.querySelector("#fav_subj3")
    
    if Name.value and Sec.value and Fsubj.value:
        classmates.append(Classmate(Name.value, Sec.value, Fsubj.value))
        Name.value = Sec.value = Fsubj.value = ""
        document.querySelector("#output").innerHTML = "Classmate added!"
