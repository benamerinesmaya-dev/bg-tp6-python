
# Import json library (Slide 33)
import json


# Check if the student is admitted (B)
# Function declaration (Slide 40, Slide 41)
# Boolean return (Slide 24)
# if condition (Slide 35)
# operators (Slide 34)
def B(moyenne: float) -> bool:
    if moyenne >= 10:
        return True
    else:
        return False


# return studennts results (A)
# Function declaration (Slide 40)
# List (Slide 26)
# for loop (Slide 38)
# Tuple indexing (Slide 28)
# Dictionary (Slide 31)
# append function (Slide 27)
# Function call (Slide 40)
# JSON  (Slide 33)
def A(students: list):
    resultats = []

    for student in students:
        matricule = student[0]
        moyenne = student[3]

        if B(moyenne) == True:
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        etudiant_res = {
            "mat": matricule,
            "result": statut
        }

        resultats.append(etudiant_res)

    return json.dumps(resultats)


# Display the students results (C)
# Function declaration (Slide 40)
# Function call (Slide 40)
# JSON (Slide 33)
# for loop (Slide 38)
# print function (Slide 16)
def C(students: list):
    res_json = A(students)

    liste_decodee = json.loads(res_json)

    for item in liste_decodee:
        print(item["mat"], ":", item["result"])


# Main program
# Main entry (Slide 55)
# List of tuples (Slide 28)
# print function (Slide 16)
if __name__ == "__main__":
    students = [
        (1000, "JOHN", "DOE", 14.5),
        (2000, "BOB", "CARLTON", 7.1),
        (3000, "RAYANE", "SMITH", 13.3)
    ]
# Function call (Slide 40)
    print(A(students))

    C(students)