#!/usr/bin/env python
# -*- coding: utf-8 -*-
from daos.course_dao import CourseDao
from models.course import Course
from datetime import date

"""
Application de gestion d'une école
"""

from business.school import School


def main() -> None:
	"""Programme principal."""
	print("""\
--------------------------
Bienvenue dans notre école
--------------------------""")

#    school: School = School()

	# initialisation d'un ensemble de cours, enseignants et élèves composant l'école
#    school.init_static()

	# affichage de la liste des cours, leur enseignant et leurs élèves
#    school.display_courses_list()

	# print(school.get_course_by_id(1))
	# print(school.get_course_by_id(2))
	# print(school.get_course_by_id(9))

if __name__ == '__main__':
	main()

	dao = CourseDao()

	# course = dao.read(7)
	#
	# if course is not None:
	# 	print("Cours trouvé :")
	# 	print("ID :", course.id)
	# 	print("Nom :", course.name)
	# 	print("Début :", course.start_date)
	# 	print("Fin :", course.end_date)
	# else:
	# 	print("Aucun cours trouvé avec cet ID.")

	new_course = Course(
		name="Technologie",
		start_date=date(2024,4,10),
		end_date=date(2024,5,10)
	)

	new_id = dao.create(new_course)

	print("Cours créé avec l'id :", new_id)
	print("Objet Python :", new_course)