def compare(found_skills, job_description):

    required = []

    job_description = job_description.lower()

    for skill in found_skills:

        if skill.lower() in job_description:

            required.append(skill)

    return required