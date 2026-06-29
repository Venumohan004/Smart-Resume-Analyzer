from skills import skills

def find_skills(resume_text):

    found = []

    resume_text = resume_text.lower()

    for skill in skills:

        if skill.lower() in resume_text:

            found.append(skill)

    return found