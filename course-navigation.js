(()=> {
'use strict';
const script=document.currentScript;
const root=script.dataset.root||'./';
const pageKey=script.dataset.page||'';
const pages={"home":{"type":"home","label":"Головна курсу"},"m1-index":{"type":"module","module":"1","label":"Вступ до Data Engineering","modulePath":"Module_1_Data_Engineering_Basics/index.html","theory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9"},"m2-index":{"type":"module","module":"2","label":"Git та інструменти розробки","modulePath":"Module_2_Git_and_Development_Tools/index.html","theory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891"},"m3-index":{"type":"module","module":"3","label":"Основи Python","modulePath":"Module_3_Python/index.html","theory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0"},"m4-index":{"type":"module","module":"4","label":"Основи SQL","modulePath":"Module_4_SQL/index.html","theory":"https://app.notion.com/p/4262777810fb8006b2bae5ddafa9be7c"},"m1-task":{"type":"lesson","module":"1","label":"Практичний кейс: завдання","path":"Module_1_Data_Engineering_Basics/practical_case_task.html","modulePath":"Module_1_Data_Engineering_Basics/index.html","moduleTheory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","theory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","practice":"Module_1_Data_Engineering_Basics/practical_case_task.html","solution":"Module_1_Data_Engineering_Basics/practical_case_solution.html","prev":null,"next":"Module_1_Data_Engineering_Basics/practical_case_solution.html","also":[{"path":"Module_1_Data_Engineering_Basics/module1_self_check_explained.html","label":"Самоперевірка"}]},"m1-solution":{"type":"lesson","module":"1","label":"Практичний кейс: приклад рішення","path":"Module_1_Data_Engineering_Basics/practical_case_solution.html","modulePath":"Module_1_Data_Engineering_Basics/index.html","moduleTheory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","theory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","practice":"Module_1_Data_Engineering_Basics/practical_case_task.html","solution":"Module_1_Data_Engineering_Basics/practical_case_solution.html","prev":"Module_1_Data_Engineering_Basics/practical_case_task.html","next":"Module_1_Data_Engineering_Basics/module1_self_check_explained.html","also":[{"path":"Module_1_Data_Engineering_Basics/module1_self_check_explained.html","label":"Самоперевірка"}]},"m1-selfcheck":{"type":"lesson","module":"1","label":"Самоперевірка","path":"Module_1_Data_Engineering_Basics/module1_self_check_explained.html","modulePath":"Module_1_Data_Engineering_Basics/index.html","moduleTheory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","theory":"https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9","practice":"Module_1_Data_Engineering_Basics/practical_case_task.html","solution":"Module_1_Data_Engineering_Basics/practical_case_solution.html","prev":"Module_1_Data_Engineering_Basics/practical_case_solution.html","next":null,"also":[{"path":"Module_1_Data_Engineering_Basics/module1_self_check_explained.html","label":"Самоперевірка"}]},"m2-21":{"type":"lesson","module":"2","label":"2.1 · Основи контролю версій","path":"Module_2_Git_and_Development_Tools/Lesson_2_1_Git_History/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb816686b1df4d6698a027","practice":"Module_2_Git_and_Development_Tools/Lesson_2_1_Git_History/index.html","solution":null,"prev":null,"next":"Module_2_Git_and_Development_Tools/Lesson_2_2_Git_Commands/index.html","also":[]},"m2-22":{"type":"lesson","module":"2","label":"2.2 · Основні команди Git","path":"Module_2_Git_and_Development_Tools/Lesson_2_2_Git_Commands/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb8134b20ddd7e3948e2b8","practice":"Module_2_Git_and_Development_Tools/Lesson_2_2_Git_Commands/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_1_Git_History/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","also":[]},"m2-23":{"type":"lesson","module":"2","label":"2.3 · Робота з гілками","path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb81909d8ac02751cc2c14","practice":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_2_Git_Commands/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","also":[{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","label":"Merge Conflicts"},{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","label":"Pull Requests"}]},"m2-23-conflict":{"type":"lesson","module":"2","label":"2.3 · Merge Conflicts","path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb81909d8ac02751cc2c14","practice":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","also":[{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","label":"Практика: гілки"},{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","label":"Merge Conflicts"},{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","label":"Pull Requests"}]},"m2-23-pr":{"type":"lesson","module":"2","label":"2.3 · Pull Requests","path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb81909d8ac02751cc2c14","practice":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_4_Repository_Organization/index.html","also":[{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html","label":"Практика: гілки"},{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html","label":"Merge Conflicts"},{"path":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","label":"Pull Requests"}]},"m2-24":{"type":"lesson","module":"2","label":"2.4 · Організація Python-проєктів","path":"Module_2_Git_and_Development_Tools/Lesson_2_4_Repository_Organization/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb8114becffb58a3722e73","practice":"Module_2_Git_and_Development_Tools/Lesson_2_4_Repository_Organization/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_5_Terminal/index.html","also":[]},"m2-25":{"type":"lesson","module":"2","label":"2.5 · Робота з терміналом","path":"Module_2_Git_and_Development_Tools/Lesson_2_5_Terminal/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb81258dc0db558da1b715","practice":"Module_2_Git_and_Development_Tools/Lesson_2_5_Terminal/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_4_Repository_Organization/index.html","next":"Module_2_Git_and_Development_Tools/Lesson_2_6_Python_Virtual_Environments/index.html","also":[]},"m2-26":{"type":"lesson","module":"2","label":"2.6 · Віртуальні середовища Python","path":"Module_2_Git_and_Development_Tools/Lesson_2_6_Python_Virtual_Environments/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/4412777810fb81cd90e2c46439f21d58","practice":"Module_2_Git_and_Development_Tools/Lesson_2_6_Python_Virtual_Environments/index.html","solution":null,"prev":"Module_2_Git_and_Development_Tools/Lesson_2_5_Terminal/index.html","next":null,"also":[]},"m3-01-hw":{"type":"lesson","module":"3","label":"Урок 1 · Вступ до Python · Домашнє завдання","path":"Module_3_Python/01_intro_python_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb816aa236e2f2de2d5666","practice":"Module_3_Python/01_intro_python_homework.html","solution":"Module_3_Python/01_intro_python_solution.html","prev":null,"next":"Module_3_Python/02_variables_types_homework.html","also":[]},"m3-01-sol":{"type":"lesson","module":"3","label":"Урок 1 · Вступ до Python · Розбір","path":"Module_3_Python/01_intro_python_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb816aa236e2f2de2d5666","practice":"Module_3_Python/01_intro_python_homework.html","solution":"Module_3_Python/01_intro_python_solution.html","prev":null,"next":"Module_3_Python/02_variables_types_homework.html","also":[]},"m3-02-hw":{"type":"lesson","module":"3","label":"Урок 2 · Змінні та типи даних · Домашнє завдання","path":"Module_3_Python/02_variables_types_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81c99e99f58a98b52e3d","practice":"Module_3_Python/02_variables_types_homework.html","solution":"Module_3_Python/02_variables_types_solution.html","prev":"Module_3_Python/01_intro_python_homework.html","next":"Module_3_Python/03_operators_expressions_homework.html","also":[]},"m3-02-sol":{"type":"lesson","module":"3","label":"Урок 2 · Змінні та типи даних · Розбір","path":"Module_3_Python/02_variables_types_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81c99e99f58a98b52e3d","practice":"Module_3_Python/02_variables_types_homework.html","solution":"Module_3_Python/02_variables_types_solution.html","prev":"Module_3_Python/01_intro_python_homework.html","next":"Module_3_Python/03_operators_expressions_homework.html","also":[]},"m3-03-hw":{"type":"lesson","module":"3","label":"Урок 3 · Оператори та вирази · Домашнє завдання","path":"Module_3_Python/03_operators_expressions_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb817bb93bfe6213e2f932","practice":"Module_3_Python/03_operators_expressions_homework.html","solution":"Module_3_Python/03_operators_expressions_solution.html","prev":"Module_3_Python/02_variables_types_homework.html","next":"Module_3_Python/04_conditionals_homework.html","also":[]},"m3-03-sol":{"type":"lesson","module":"3","label":"Урок 3 · Оператори та вирази · Розбір","path":"Module_3_Python/03_operators_expressions_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb817bb93bfe6213e2f932","practice":"Module_3_Python/03_operators_expressions_homework.html","solution":"Module_3_Python/03_operators_expressions_solution.html","prev":"Module_3_Python/02_variables_types_homework.html","next":"Module_3_Python/04_conditionals_homework.html","also":[]},"m3-04-hw":{"type":"lesson","module":"3","label":"Урок 4 · Умовні конструкції · Домашнє завдання","path":"Module_3_Python/04_conditionals_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb810c8c34e5b3f59c19f6","practice":"Module_3_Python/04_conditionals_homework.html","solution":"Module_3_Python/04_conditionals_solution.html","prev":"Module_3_Python/03_operators_expressions_homework.html","next":"Module_3_Python/05_loops_homework.html","also":[]},"m3-04-sol":{"type":"lesson","module":"3","label":"Урок 4 · Умовні конструкції · Розбір","path":"Module_3_Python/04_conditionals_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb810c8c34e5b3f59c19f6","practice":"Module_3_Python/04_conditionals_homework.html","solution":"Module_3_Python/04_conditionals_solution.html","prev":"Module_3_Python/03_operators_expressions_homework.html","next":"Module_3_Python/05_loops_homework.html","also":[]},"m3-05-hw":{"type":"lesson","module":"3","label":"Урок 5 · Цикли · Домашнє завдання","path":"Module_3_Python/05_loops_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81a7b828fb7500a5d3e7","practice":"Module_3_Python/05_loops_homework.html","solution":"Module_3_Python/05_loops_solution.html","prev":"Module_3_Python/04_conditionals_homework.html","next":"Module_3_Python/06_lists_tuples_homework.html","also":[]},"m3-05-sol":{"type":"lesson","module":"3","label":"Урок 5 · Цикли · Розбір","path":"Module_3_Python/05_loops_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81a7b828fb7500a5d3e7","practice":"Module_3_Python/05_loops_homework.html","solution":"Module_3_Python/05_loops_solution.html","prev":"Module_3_Python/04_conditionals_homework.html","next":"Module_3_Python/06_lists_tuples_homework.html","also":[]},"m3-06-hw":{"type":"lesson","module":"3","label":"Урок 6 · Списки та кортежі · Домашнє завдання","path":"Module_3_Python/06_lists_tuples_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb8115a090f5fcd4f1e066","practice":"Module_3_Python/06_lists_tuples_homework.html","solution":"Module_3_Python/06_lists_tuples_solution.html","prev":"Module_3_Python/05_loops_homework.html","next":"Module_3_Python/07_dicts_sets_homework.html","also":[]},"m3-06-sol":{"type":"lesson","module":"3","label":"Урок 6 · Списки та кортежі · Розбір","path":"Module_3_Python/06_lists_tuples_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb8115a090f5fcd4f1e066","practice":"Module_3_Python/06_lists_tuples_homework.html","solution":"Module_3_Python/06_lists_tuples_solution.html","prev":"Module_3_Python/05_loops_homework.html","next":"Module_3_Python/07_dicts_sets_homework.html","also":[]},"m3-07-hw":{"type":"lesson","module":"3","label":"Урок 7 · Словники та множини · Домашнє завдання","path":"Module_3_Python/07_dicts_sets_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81baad80f26aed4c13d7","practice":"Module_3_Python/07_dicts_sets_homework.html","solution":"Module_3_Python/07_dicts_sets_solution.html","prev":"Module_3_Python/06_lists_tuples_homework.html","next":"Module_3_Python/08_functions_homework.html","also":[]},"m3-07-sol":{"type":"lesson","module":"3","label":"Урок 7 · Словники та множини · Розбір","path":"Module_3_Python/07_dicts_sets_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81baad80f26aed4c13d7","practice":"Module_3_Python/07_dicts_sets_homework.html","solution":"Module_3_Python/07_dicts_sets_solution.html","prev":"Module_3_Python/06_lists_tuples_homework.html","next":"Module_3_Python/08_functions_homework.html","also":[]},"m3-08-hw":{"type":"lesson","module":"3","label":"Урок 8 · Функції · Домашнє завдання","path":"Module_3_Python/08_functions_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81e6a935f6dcc0cf5e7c","practice":"Module_3_Python/08_functions_homework.html","solution":"Module_3_Python/08_functions_solution.html","prev":"Module_3_Python/07_dicts_sets_homework.html","next":"Module_3_Python/09_strings_dates_homework.html","also":[]},"m3-08-sol":{"type":"lesson","module":"3","label":"Урок 8 · Функції · Розбір","path":"Module_3_Python/08_functions_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81e6a935f6dcc0cf5e7c","practice":"Module_3_Python/08_functions_homework.html","solution":"Module_3_Python/08_functions_solution.html","prev":"Module_3_Python/07_dicts_sets_homework.html","next":"Module_3_Python/09_strings_dates_homework.html","also":[]},"m3-09-hw":{"type":"lesson","module":"3","label":"Урок 9 · Робота з рядками та датами · Домашнє завдання","path":"Module_3_Python/09_strings_dates_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb818c9a29c07da70da38a","practice":"Module_3_Python/09_strings_dates_homework.html","solution":"Module_3_Python/09_strings_dates_solution.html","prev":"Module_3_Python/08_functions_homework.html","next":"Module_3_Python/10_files_homework.html","also":[]},"m3-09-sol":{"type":"lesson","module":"3","label":"Урок 9 · Робота з рядками та датами · Розбір","path":"Module_3_Python/09_strings_dates_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb818c9a29c07da70da38a","practice":"Module_3_Python/09_strings_dates_homework.html","solution":"Module_3_Python/09_strings_dates_solution.html","prev":"Module_3_Python/08_functions_homework.html","next":"Module_3_Python/10_files_homework.html","also":[]},"m3-10-hw":{"type":"lesson","module":"3","label":"Урок 10 · Робота з файлами · Домашнє завдання","path":"Module_3_Python/10_files_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb817b864ae7cbe7684e97","practice":"Module_3_Python/10_files_homework.html","solution":"Module_3_Python/10_files_solution.html","prev":"Module_3_Python/09_strings_dates_homework.html","next":"Module_3_Python/11_exceptions_homework.html","also":[]},"m3-10-sol":{"type":"lesson","module":"3","label":"Урок 10 · Робота з файлами · Розбір","path":"Module_3_Python/10_files_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb817b864ae7cbe7684e97","practice":"Module_3_Python/10_files_homework.html","solution":"Module_3_Python/10_files_solution.html","prev":"Module_3_Python/09_strings_dates_homework.html","next":"Module_3_Python/11_exceptions_homework.html","also":[]},"m3-11-hw":{"type":"lesson","module":"3","label":"Урок 11 · Обробка помилок · Домашнє завдання","path":"Module_3_Python/11_exceptions_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81d6a2d3fc20fda34efa","practice":"Module_3_Python/11_exceptions_homework.html","solution":"Module_3_Python/11_exceptions_solution.html","prev":"Module_3_Python/10_files_homework.html","next":"Module_3_Python/12_modules_environment_homework.html","also":[]},"m3-11-sol":{"type":"lesson","module":"3","label":"Урок 11 · Обробка помилок · Розбір","path":"Module_3_Python/11_exceptions_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81d6a2d3fc20fda34efa","practice":"Module_3_Python/11_exceptions_homework.html","solution":"Module_3_Python/11_exceptions_solution.html","prev":"Module_3_Python/10_files_homework.html","next":"Module_3_Python/12_modules_environment_homework.html","also":[]},"m3-12-hw":{"type":"lesson","module":"3","label":"Урок 12 · Модулі та організація Python-проєкту · Домашнє завдання","path":"Module_3_Python/12_modules_environment_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81848473f7864c2b83fc","practice":"Module_3_Python/12_modules_environment_homework.html","solution":"Module_3_Python/12_modules_environment_solution.html","prev":"Module_3_Python/11_exceptions_homework.html","next":"Module_3_Python/13_pandas_homework.html","also":[]},"m3-12-sol":{"type":"lesson","module":"3","label":"Урок 12 · Модулі та організація Python-проєкту · Розбір","path":"Module_3_Python/12_modules_environment_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb81848473f7864c2b83fc","practice":"Module_3_Python/12_modules_environment_homework.html","solution":"Module_3_Python/12_modules_environment_solution.html","prev":"Module_3_Python/11_exceptions_homework.html","next":"Module_3_Python/13_pandas_homework.html","also":[]},"m3-13-hw":{"type":"lesson","module":"3","label":"Урок 13 · Основи Pandas · Домашнє завдання","path":"Module_3_Python/13_pandas_homework.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb811bbe06c47bd0ebc04f","practice":"Module_3_Python/13_pandas_homework.html","solution":"Module_3_Python/13_pandas_solution.html","prev":"Module_3_Python/12_modules_environment_homework.html","next":null,"also":[]},"m3-13-sol":{"type":"lesson","module":"3","label":"Урок 13 · Основи Pandas · Розбір","path":"Module_3_Python/13_pandas_solution.html","modulePath":"Module_3_Python/index.html","moduleTheory":"https://app.notion.com/p/40a2777810fb80079e97cb696f6597a0","theory":"https://app.notion.com/p/4312777810fb811bbe06c47bd0ebc04f","practice":"Module_3_Python/13_pandas_homework.html","solution":"Module_3_Python/13_pandas_solution.html","prev":"Module_3_Python/12_modules_environment_homework.html","next":null,"also":[]},"m2-final-project":{"type":"project","module":"2","label":"Фінальний проєкт","path":"Module_2_Git_and_Development_Tools/Final_Project/index.html","modulePath":"Module_2_Git_and_Development_Tools/index.html","moduleTheory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","theory":"https://app.notion.com/p/43c2777810fb81e3a34cd24e277ef891","practice":"Module_2_Git_and_Development_Tools/Final_Project/index.html"},"m4-setup":{"module":"4","label":"Підключення до бази даних"},"m4-1":{"module":"4","label":"1 · Introduction to SQL"},"m4-2":{"module":"4","label":"2 · Database Fundamentals"},"m4-3":{"module":"4","label":"3 · Basis of selection I"},"m4-4":{"module":"4","label":"4 · Basis of selection II"},"m4-5":{"module":"4","label":"5 · Data Manipulation (DML)"},"m4-6":{"module":"4","label":"6 · Advanced SQL"},"m4-7":{"module":"4","label":"7 · Databases and Tables"}};
const groups=[{"n":"0","label":"Встановлення та налаштування середовища","path":"index.html","items":[{"label":"Огляд модуля","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb818da748f50b1e6b1f41",true]]},{"label":"0.1 · Python та PyCharm","links":[["Урок у Notion","https://app.notion.com/p/4312777810fb81f1a9c8d3d802aaf228",true]]},{"label":"0.2 · PostgreSQL та DBeaver","links":[["Урок у Notion","https://app.notion.com/p/4312777810fb81da9f82ef631aca71f8",true]]},{"label":"0.3 · Git та GitHub","links":[["Урок у Notion","https://app.notion.com/p/4312777810fb81d0bd48e6b86709db68",true]]},{"label":"0.4 · Docker Desktop та Compose","links":[["Урок у Notion","https://app.notion.com/p/4312777810fb81e8ac73cf5a3aa8d56f",true]]},{"label":"0.5 · Перший запуск Airflow","links":[["Урок у Notion","https://app.notion.com/p/4312777810fb81e5bd13ea5dc7b50627",true]]}]},{"n":"1","label":"Вступ до Data Engineering","path":"Module_1_Data_Engineering_Basics/index.html","items":[{"label":"Теорія · Вступ до Data Engineering","links":[["Відкрити в Notion","https://app.notion.com/p/42f2777810fb817cbfafca89bddf17f9",true]]},{"label":"Практичний кейс","links":[["Завдання","Module_1_Data_Engineering_Basics/practical_case_task.html"],["Розбір","Module_1_Data_Engineering_Basics/practical_case_solution.html"],["Самоперевірка","Module_1_Data_Engineering_Basics/module1_self_check_explained.html"]]}]},{"n":"2","label":"Git та інструменти розробки","path":"Module_2_Git_and_Development_Tools/index.html","items":[{"label":"2.1 · Основи контролю версій","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb816686b1df4d6698a027",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_1_Git_History/index.html"]]},{"label":"2.2 · Основні команди Git","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb8134b20ddd7e3948e2b8",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_2_Git_Commands/index.html"]]},{"label":"2.3 · Робота з гілками","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb81909d8ac02751cc2c14",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_3_Git_Branches/index.html"],["Merge Conflicts","Module_2_Git_and_Development_Tools/Lesson_2_3_Merge_Conflicts/index.html"],["Pull Requests","Module_2_Git_and_Development_Tools/Lesson_2_3_Pull_Requests/index.html"]]},{"label":"2.4 · Організація проєктів","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb8114becffb58a3722e73",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_4_Repository_Organization/index.html"]]},{"label":"2.5 · Робота з терміналом","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb81258dc0db558da1b715",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_5_Terminal/index.html"]]},{"label":"2.6 · Віртуальні середовища Python","links":[["Теорія в Notion","https://app.notion.com/p/4412777810fb81cd90e2c46439f21d58",true],["Урок","Module_2_Git_and_Development_Tools/Lesson_2_6_Python_Virtual_Environments/index.html"]]},{"label":"Фінальний проєкт","links":[["Теорія в Notion",null,true],["Відкрити","Module_2_Git_and_Development_Tools/Final_Project/index.html"]]}]},{"n":"3","label":"Основи Python","path":"Module_3_Python/index.html","items":[{"label":"Урок 1 · Вступ до Python","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb816aa236e2f2de2d5666",true],["Завдання","Module_3_Python/01_intro_python_homework.html"],["Розбір","Module_3_Python/01_intro_python_solution.html"]]},{"label":"Урок 2 · Змінні та типи даних","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81c99e99f58a98b52e3d",true],["Завдання","Module_3_Python/02_variables_types_homework.html"],["Розбір","Module_3_Python/02_variables_types_solution.html"]]},{"label":"Урок 3 · Оператори та вирази","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb817bb93bfe6213e2f932",true],["Завдання","Module_3_Python/03_operators_expressions_homework.html"],["Розбір","Module_3_Python/03_operators_expressions_solution.html"]]},{"label":"Урок 4 · Умовні конструкції","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb810c8c34e5b3f59c19f6",true],["Завдання","Module_3_Python/04_conditionals_homework.html"],["Розбір","Module_3_Python/04_conditionals_solution.html"]]},{"label":"Урок 5 · Цикли","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81a7b828fb7500a5d3e7",true],["Завдання","Module_3_Python/05_loops_homework.html"],["Розбір","Module_3_Python/05_loops_solution.html"]]},{"label":"Урок 6 · Списки та кортежі","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb8115a090f5fcd4f1e066",true],["Завдання","Module_3_Python/06_lists_tuples_homework.html"],["Розбір","Module_3_Python/06_lists_tuples_solution.html"]]},{"label":"Урок 7 · Словники та множини","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81baad80f26aed4c13d7",true],["Завдання","Module_3_Python/07_dicts_sets_homework.html"],["Розбір","Module_3_Python/07_dicts_sets_solution.html"]]},{"label":"Урок 8 · Функції","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81e6a935f6dcc0cf5e7c",true],["Завдання","Module_3_Python/08_functions_homework.html"],["Розбір","Module_3_Python/08_functions_solution.html"]]},{"label":"Урок 9 · Робота з рядками та датами","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb818c9a29c07da70da38a",true],["Завдання","Module_3_Python/09_strings_dates_homework.html"],["Розбір","Module_3_Python/09_strings_dates_solution.html"]]},{"label":"Урок 10 · Робота з файлами","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb817b864ae7cbe7684e97",true],["Завдання","Module_3_Python/10_files_homework.html"],["Розбір","Module_3_Python/10_files_solution.html"]]},{"label":"Урок 11 · Обробка помилок","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81d6a2d3fc20fda34efa",true],["Завдання","Module_3_Python/11_exceptions_homework.html"],["Розбір","Module_3_Python/11_exceptions_solution.html"]]},{"label":"Урок 12 · Модулі та організація Python-проєкту","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb81848473f7864c2b83fc",true],["Завдання","Module_3_Python/12_modules_environment_homework.html"],["Розбір","Module_3_Python/12_modules_environment_solution.html"]]},{"label":"Урок 13 · Основи Pandas","links":[["Теорія в Notion","https://app.notion.com/p/4312777810fb811bbe06c47bd0ebc04f",true],["Завдання","Module_3_Python/13_pandas_homework.html"],["Розбір","Module_3_Python/13_pandas_solution.html"]]}]},{"n":"4","label":"Основи SQL","path":"Module_4_SQL/index.html","items":[{"label":"Підключення до бази даних","links":[["Теорія в Notion","https://app.notion.com/p/42e2777810fb80cebcffe428e74fe949",true]]},{"label":"1 · Introduction to SQL","links":[["Теорія в Notion","https://app.notion.com/p/4272777810fb80389954c85bcfefcd3d",true]]},{"label":"2 · Database Fundamentals","links":[["Теорія в Notion","https://app.notion.com/p/4272777810fb80ffb68ef3d7d73c4a29",true]]},{"label":"3 · Основи вибірки даних I","links":[["Теорія в Notion","https://app.notion.com/p/4262777810fb801bae93ff555ef9e603",true],["Завдання","Module_4_SQL/03_selection_1_task.html"],["Розбір","Module_4_SQL/03_selection_1_solution.html"]]},{"label":"4 · Основи вибірки даних II","links":[["Теорія в Notion","https://app.notion.com/p/4272777810fb80cd8eefe74f1d08e106",true],["Завдання","Module_4_SQL/04_selection_2_task.html"],["Розбір","Module_4_SQL/04_selection_2_solution.html"]]},{"label":"5 · Маніпулювання даними (DML)","links":[["Теорія в Notion","https://app.notion.com/p/4272777810fb806e953ec7eadc121da2",true],["Завдання","Module_4_SQL/05_data_manipulation_task.html"],["Розбір","Module_4_SQL/05_data_manipulation_solution.html"]]},{"label":"6 · Розширений SQL","links":[["Теорія в Notion","https://app.notion.com/p/4282777810fb80caa8dbe71574be4528",true],["Завдання","Module_4_SQL/06_advanced_sql_task.html"],["Розбір","Module_4_SQL/06_advanced_sql_solution.html"]]},{"label":"7 · Бази даних і таблиці","links":[["Теорія в Notion","https://app.notion.com/p/42e2777810fb8055912df69774cfd76f",true],["Завдання","Module_4_SQL/07_databases_tables_task.html"],["Розбір","Module_4_SQL/07_databases_tables_solution.html"]]}]},{"n":"5","label":"Python для роботи з даними","path":"Module_5_Python_Data_Work/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb8120b49fdd010c72bb3a",true]]},{"label":"Практика Pandas · 15 задач","links":[["Відкрити завдання","Module_5_Python_Data_Work/Practice_Lab/index.html"]]},{"label":"Підсумковий проєкт","links":[["Відкрити","Module_5_Python_Data_Work/Final_Project/index.html"]]}]},{"n":"6","label":"PostgreSQL та моделювання даних","path":"Module_6_PostgreSQL_Modeling/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb812b90ead4fe5add0687",true]]},{"label":"Практикум моделювання · 12 задач","links":[["Відкрити завдання","Module_6_PostgreSQL_Modeling/Practice_Lab/index.html"]]}]},{"n":"7","label":"Data Pipelines та ETL","path":"Module_7_ETL_Pipelines/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb8101b661fd5288c0f302",true]]},{"label":"Практикум ETL · 12 сценаріїв","links":[["Відкрити завдання","Module_7_ETL_Pipelines/Practice_Lab/index.html"]]}]},{"n":"8","label":"Docker та контейнеризація","path":"Module_8_Docker/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb810aa6a9d29b9d0025fe",true]]},{"label":"Практикум Docker · 12 сценаріїв","links":[["Відкрити завдання","Module_8_Docker/Practice_Lab/index.html"]]}]},{"n":"9","label":"Big Data та Apache Spark","path":"Module_9_Spark/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb81ebb4ecdb7a2bce2070",true]]},{"label":"Практикум Spark · 12 сценаріїв","links":[["Відкрити завдання","Module_9_Spark/Practice_Lab/index.html"]]}]},{"n":"10","label":"Data Quality та тестування","path":"Module_10_Data_Quality/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb811aad40e326727394a9",true]]},{"label":"Практикум Data Quality · 12 сценаріїв","links":[["Відкрити завдання","Module_10_Data_Quality/Practice_Lab/index.html"]]}]},{"n":"11","label":"Apache Airflow та оркестрація","path":"Module_11_Airflow/index.html","items":[{"label":"Теорія модуля","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb81b2a0a0d4d0d2732ed2",true]]},{"label":"Практикум Airflow · 12 сценаріїв","links":[["Відкрити завдання","Module_11_Airflow/Practice_Lab/index.html"]]}]},{"n":"12","label":"Підсумковий Data Engineering проєкт","path":"Module_12_Final_Project/index.html","items":[{"label":"Теорія та критерії проєкту","links":[["Відкрити в Notion","https://app.notion.com/p/4422777810fb81b28684ca2636d11df5",true]]},{"label":"Фінальний проєкт · 7 етапів","links":[["Відкрити проєкт","Module_12_Final_Project/index.html"]]}]},{"n":"LAB","label":"Локальна практика","path":"index.html","items":[{"label":"Модуль 1 · Основи DE","links":[["Відкрити завдання","Module_1_Data_Engineering_Basics/Practice_Lab/index.html"]]},{"label":"Модуль 2 · Git","links":[["Відкрити завдання","Module_2_Git_and_Development_Tools/Practice_Lab/index.html"]]},{"label":"Модуль 3 · Python · 44 задачі","links":[["Відкрити завдання","Module_3_Python/Practice_Lab/index.html"]]},{"label":"Модуль 4 · SQL · 44 задачі","links":[["Відкрити завдання","Module_4_SQL/Practice_Lab/index.html"]]},{"label":"Модуль 5 · Pandas","links":[["Відкрити завдання","Module_5_Python_Data_Work/Practice_Lab/index.html"]]},{"label":"Модуль 6 · PostgreSQL","links":[["Відкрити завдання","Module_6_PostgreSQL_Modeling/Practice_Lab/index.html"]]},{"label":"Модуль 7 · ETL","links":[["Відкрити завдання","Module_7_ETL_Pipelines/Practice_Lab/index.html"]]},{"label":"Модуль 8 · Docker","links":[["Відкрити завдання","Module_8_Docker/Practice_Lab/index.html"]]},{"label":"Модуль 9 · Spark","links":[["Відкрити завдання","Module_9_Spark/Practice_Lab/index.html"]]},{"label":"Модуль 10 · Data Quality","links":[["Відкрити завдання","Module_10_Data_Quality/Practice_Lab/index.html"]]},{"label":"Модуль 11 · Airflow","links":[["Відкрити завдання","Module_11_Airflow/Practice_Lab/index.html"]]}]}];
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const href=(path,external)=>external?path:root+path;
const current=pages[pageKey]||{};
const link=(label,path,external)=>'<a class="dem-nav-link" href="'+esc(href(path,external))+'" '+(external?'target="_blank" rel="noopener noreferrer"':'')+' data-nav-search="'+esc(label.toLowerCase())+'" data-path="'+esc(path)+'">'+esc(label)+'</a>';
const moduleMarkup=groups.map(g=>{
 const items=g.items.map(item=>{
  const links=item.links.map(x=>link(x[0],x[1],!!x[2])).join('');
  return '<div class="dem-nav-lesson"><div class="dem-nav-lesson-title">'+esc(item.label)+'</div><div class="dem-nav-sub">'+links+'</div></div>';
 }).join('');
 return '<details class="dem-nav-module" open><summary><span class="dem-module-number">М'+g.n+'</span><span>'+esc(g.label)+'</span></summary><a class="dem-nav-module-home" href="'+esc(root+g.path)+'">Огляд модуля →</a>'+items+'</details>';
}).join('');
const aside=document.createElement('aside');
aside.className='dem-sidebar';
aside.id='dem-course-sidebar';
aside.setAttribute('aria-label','Структура курсу');
aside.innerHTML='<div class="dem-sidebar-head"><a class="dem-brand" href="'+esc(root+'index.html')+'"><span class="dem-brand-mark">DE</span><span><b>Data Engineering</b><small>MENTOR · НАВЧАЛЬНИЙ ШЛЯХ</small></span></a></div><div class="dem-sidebar-tools"><label class="dem-search-label" for="dem-nav-search">Швидкий пошук</label><input id="dem-nav-search" type="search" placeholder="Знайти урок або тему…"><a class="dem-home-link" href="'+esc(root+'index.html')+'">⌂ Головна курсу</a></div><nav class="dem-sidebar-nav">'+moduleMarkup+'</nav><div class="dem-sidebar-foot">Обери будь-який урок — перехід доступний з кожної HTML-сторінки.</div>';
const toggle=document.createElement('button');
toggle.className='dem-menu-toggle';toggle.type='button';toggle.setAttribute('aria-controls','dem-course-sidebar');toggle.setAttribute('aria-expanded','false');toggle.textContent='☰ Навігація курсу';
const overlay=document.createElement('button');
overlay.className='dem-sidebar-overlay';overlay.type='button';overlay.setAttribute('aria-label','Закрити навігацію');
const style=document.createElement('style');
style.textContent=`
body{margin-left:292px!important;min-width:0}
.dem-sidebar{position:fixed;z-index:10000;left:0;top:0;bottom:0;width:292px;background:#202a26;color:#edf3ee;display:flex;flex-direction:column;box-shadow:5px 0 24px rgba(20,35,27,.13);font:14px/1.45 Inter,Segoe UI,Arial,sans-serif}
.dem-sidebar-head{padding:20px 17px 16px;border-bottom:1px solid rgba(255,255,255,.12)}
.dem-brand{display:flex;align-items:center;gap:11px;color:#fff;text-decoration:none}.dem-brand-mark{display:grid;place-items:center;width:40px;height:40px;border:1px solid #789681;border-radius:11px;color:#c6d9cb;font-weight:900;font-size:15px}.dem-brand b{display:block;font-size:15px;letter-spacing:.01em}.dem-brand small{display:block;margin-top:3px;color:#aebdb4;font-size:9px;letter-spacing:.13em}
.dem-sidebar-tools{padding:13px 15px 10px;border-bottom:1px solid rgba(255,255,255,.1)}
.dem-search-label{display:block;color:#b9cbbf;font-size:11px;font-weight:700;margin:0 0 6px}
#dem-nav-search{width:100%;padding:10px 11px;border:1px solid #53665a;border-radius:8px;background:#2b3931;color:#fff;font:13px Inter,Segoe UI,Arial,sans-serif;outline:none}
#dem-nav-search::placeholder{color:#aebdb4}#dem-nav-search:focus{border-color:#a6c2ad;box-shadow:0 0 0 2px rgba(166,194,173,.2)}
.dem-home-link{display:block;margin-top:10px;color:#d9e6dc;text-decoration:none;font-weight:700;padding:7px 9px;border-radius:7px;background:rgba(255,255,255,.06)}
.dem-sidebar-nav{overflow-y:auto;overscroll-behavior:contain;padding:8px 10px 14px;flex:1}
.dem-nav-module{border-bottom:1px solid rgba(255,255,255,.09);padding:4px 0 8px}
.dem-nav-module summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:9px;padding:9px 7px;color:#fff;font-weight:750;font-size:13px;border-radius:7px}
.dem-nav-module summary::-webkit-details-marker{display:none}.dem-nav-module summary:after{content:'▾';margin-left:auto;color:#a9c0ae}.dem-nav-module:not([open]) summary:after{content:'▸'}
.dem-module-number{display:grid;place-items:center;min-width:28px;height:25px;border-radius:7px;background:#365943;color:#e8f2eb;font-size:11px}
.dem-nav-module-home{display:block;color:#a9cbb1;text-decoration:none;font-size:11px;padding:0 9px 7px 44px}
.dem-nav-lesson{padding:5px 5px 6px 11px;border-left:1px solid rgba(255,255,255,.13);margin:2px 0 5px 13px}
.dem-nav-lesson-title{color:#e1e9e3;font-size:12px;font-weight:700;margin:0 0 4px}
.dem-nav-sub{display:flex;flex-wrap:wrap;gap:4px 10px}
.dem-nav-link{color:#aebdb4;text-decoration:none;font-size:11px;padding:3px 5px;border-radius:5px}
.dem-nav-link:hover,.dem-home-link:hover{color:#fff;background:rgba(255,255,255,.1)}
.dem-nav-link.dem-active{color:#fff;background:#3d684b;font-weight:800}
.dem-nav-link[hidden],.dem-nav-lesson[hidden],.dem-nav-module[hidden]{display:none!important}
.dem-sidebar-foot{padding:10px 15px;color:#9eafa3;font-size:10px;border-top:1px solid rgba(255,255,255,.1)}
.dem-menu-toggle,.dem-sidebar-overlay{display:none}
.dem-sidebar a:focus-visible,.dem-menu-toggle:focus-visible{outline:2px solid #a6c2ad;outline-offset:2px}
@media(max-width:850px){
 body{margin-left:0!important;padding-top:56px}
 .dem-sidebar{transform:translateX(-105%);transition:transform .22s ease;box-shadow:8px 0 28px rgba(0,0,0,.24)}
 body.dem-sidebar-open .dem-sidebar{transform:translateX(0)}
 .dem-menu-toggle{display:block;position:fixed;z-index:10002;top:10px;left:10px;border:1px solid #53665a;border-radius:9px;padding:9px 13px;background:#202a26;color:#fff;font:700 13px Inter,Segoe UI,Arial,sans-serif;box-shadow:0 3px 12px rgba(0,0,0,.15)}
 body.dem-sidebar-open .dem-menu-toggle{left:302px}
 .dem-sidebar-overlay{display:none;position:fixed;inset:0;z-index:9998;background:rgba(10,20,14,.42);border:0}
 body.dem-sidebar-open .dem-sidebar-overlay{display:block}
}
@media(max-width:420px){.dem-sidebar{width:min(292px,86vw)}body.dem-sidebar-open .dem-menu-toggle{left:min(302px,calc(86vw + 10px))}}
`;

/* Shared visual theme for every course page */
style.textContent += `
:root{
 --dem-bg:#f3f6f3;--dem-paper:#ffffff;--dem-ink:#202a26;--dem-muted:#64736a;
 --dem-line:#dce5de;--dem-green:#315b45;--dem-green-dark:#244735;--dem-sage:#eaf1ec;
 --dem-shadow:0 8px 24px rgba(32,52,39,.055);
}
html{scroll-behavior:smooth}
body{background:var(--dem-bg)!important;color:var(--dem-ink)!important;font-family:Inter,"Segoe UI",Arial,sans-serif!important;line-height:1.72!important}
.wrap,main.wrap,body>main{max-width:1160px!important}body>main{margin-left:auto!important;margin-right:auto!important;padding-bottom:56px!important}
h1,h2,h3,h4{color:var(--dem-ink);letter-spacing:-.025em}
h1{font-weight:800!important;line-height:1.12!important}
h2{font-weight:760!important;line-height:1.25!important;margin-top:28px!important}
h3{font-weight:720!important;line-height:1.3!important}
p,li{line-height:1.75}
p{max-width:88ch}
.hero,.wrap>header.hero,main>header.hero,body>header,main.wrap>header:not(.hero){
 background:linear-gradient(135deg,#202a26 0%,#293b30 62%,#315b45 100%)!important;
 color:#f5faf6!important;border:1px solid rgba(255,255,255,.08)!important;
 border-bottom:4px solid #789681!important;border-radius:20px!important;
 padding:clamp(24px,3.4vw,38px)!important;
 box-shadow:0 14px 34px rgba(27,45,34,.13)!important;
}
.hero h1,.hero h2,.hero h3,.hero b,.hero strong,body>header h1,body>header h2,main.wrap>header:not(.hero) h1{color:#fff!important}
.hero p,.hero .muted,body>header p,main.wrap>header:not(.hero) p{color:#d5e2d9!important}
.eyebrow,.kicker{letter-spacing:.14em!important}
.card,.section,.step,.panel,.task-card,.exercise-card{
 background:var(--dem-paper)!important;border:1px solid var(--dem-line)!important;
 border-radius:16px!important;padding:clamp(18px,2.2vw,26px)!important;
 box-shadow:var(--dem-shadow)!important;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease;
}
.card:hover,.step:hover,.task-card:hover,.exercise-card:hover{
 border-color:#bfd0c3!important;box-shadow:0 12px 28px rgba(32,52,39,.09)!important;
}
.callout,.check,.warning,.solution{
 border-radius:12px!important;padding:16px 19px!important;margin:20px 0!important;
}
.callout{background:#edf4ee!important;border-left:4px solid #6e9678!important}
.check{background:#edf7f0!important;border-left:4px solid #4c8a61!important}
.warning{background:#fff6e9!important;border-left:4px solid #c18a43!important}
.solution{background:#f1f6f2!important;border-left:4px solid #789681!important}
.pill,.badge,.tag{
 border:1px solid #d8e5da!important;border-radius:999px!important;
 background:var(--dem-sage)!important;color:var(--dem-green-dark)!important;
 font-weight:750!important;padding:5px 11px!important;
}
a{color:var(--dem-green)!important;text-underline-offset:3px}
a:hover{color:#1e4931!important;text-decoration:underline!important}
.nav{gap:10px 16px!important;align-items:center}
.nav a,.btn,.button{
 border-radius:9px!important;transition:background .18s ease,transform .18s ease;
}
.btn,.button{
 display:inline-flex!important;align-items:center;justify-content:center;
 padding:10px 15px!important;background:var(--dem-green)!important;color:#fff!important;
 border:1px solid var(--dem-green)!important;text-decoration:none!important;font-weight:750!important;
}
.btn:hover,.button:hover{background:var(--dem-green-dark)!important;color:#fff!important;transform:translateY(-1px)}
pre{
 background:#17221d!important;color:#e8f0ea!important;border:1px solid #2d4134!important;
 border-radius:13px!important;padding:19px 21px!important;line-height:1.7!important;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.04),0 5px 16px rgba(20,35,26,.08)!important;
 tab-size:4;max-width:100%;
}
pre code{color:inherit!important;background:transparent!important}
code:not(pre code){background:#edf2ee!important;color:#294d37!important;border:1px solid #e0e9e2;border-radius:5px!important;padding:2px 6px!important}
table{border-collapse:separate!important;border-spacing:0!important;width:100%;overflow:hidden;border:1px solid var(--dem-line);border-radius:12px;background:#fff}
th{background:#eaf1ec!important;color:#294d37!important;font-weight:750}
th,td{padding:11px 13px!important;border-bottom:1px solid var(--dem-line)!important;text-align:left;vertical-align:top}
tr:last-child td{border-bottom:0!important}
input:not([type=checkbox]):not([type=radio]),textarea,select{
 border:1px solid #cbd8ce!important;border-radius:9px!important;padding:11px 13px!important;
 background:#fff!important;color:var(--dem-ink)!important;font:inherit!important;max-width:100%;
}
input:focus,textarea:focus,select:focus{outline:3px solid #dcebe0!important;border-color:#789681!important}
img,svg,video{max-width:100%;height:auto}
hr{border:0;border-top:1px solid var(--dem-line);margin:28px 0}
::selection{background:#cfe0d2;color:#203629}
:focus-visible{outline:3px solid #91b39a;outline-offset:3px}
@media(max-width:850px){
 body{line-height:1.68!important}
 .wrap,main.wrap{max-width:100%!important}
 .card,.section,.step,.panel,.task-card,.exercise-card{padding:18px!important}
 pre{padding:15px!important;font-size:13px!important}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{transition:none!important}}
`;


/* Extended components: module catalogues, assignments, walkthroughs and diagrams */
style.textContent += `
.grid{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:16px!important;align-items:stretch}
.grid>.lesson,.grid>.card,.grid>.step,.grid>.node,.lesson,.links-card{
 display:flex;flex-direction:column;min-width:0;background:#fff!important;
 border:1px solid var(--dem-line)!important;border-radius:16px!important;
 padding:clamp(18px,2.1vw,25px)!important;box-shadow:var(--dem-shadow)!important;
}
.grid>.lesson:hover,.lesson:hover,.grid>.step:hover{
 transform:translateY(-3px);border-color:#b9cdbd!important;
 box-shadow:0 14px 30px rgba(32,52,39,.09)!important;
}
.lesson h2,.lesson h3,.step h2,.step h3,.card h2,.card h3{margin-top:10px!important}
.lesson p,.step p,.card p{color:var(--dem-muted)}
.links,.actions,.nav{display:flex;align-items:center;flex-wrap:wrap;gap:9px 13px}
.links{margin-top:auto;padding-top:14px}
.links a,.actions a{font-size:12px;font-weight:800}
.section{margin:22px 0!important;padding:clamp(18px,2.5vw,28px)!important;background:#fff!important;border:1px solid var(--dem-line)!important;border-radius:17px!important;box-shadow:var(--dem-shadow)!important}
.notice,.info,.hint,.status{
 border-radius:12px!important;padding:15px 18px!important;margin:18px 0!important;
 border:1px solid #dce8de!important;background:#f4f8f4!important;color:#34483a!important;
}
.notice,.info{border-left:4px solid #789681!important}
.hint{border-left:4px solid #8cae92!important;background:#f0f6f0!important}
.status{border-left:4px solid #6b9b78!important}
.warning{border-color:#f0dfc6!important;background:#fff8ed!important;color:#62451f!important}
.num{display:inline-flex;align-items:center;align-self:flex-start;background:#eaf1ec!important;color:#315b45!important;border:1px solid #d7e4d9!important;border-radius:8px!important;padding:5px 10px!important;font-size:11px!important;font-weight:850!important;letter-spacing:.06em}
.diagram{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:12px;margin:20px 0;padding:16px;background:#f1f5f1;border:1px solid var(--dem-line);border-radius:15px}
.diagram .node{padding:17px;background:#fff;border:1px solid #d6e2d8;border-radius:12px;box-shadow:0 4px 12px rgba(32,52,39,.04)}
.diagram .node strong,.diagram .node b{display:block;color:#294d37;margin-bottom:6px}
.diagram .node small{color:#65756a;line-height:1.55}
.pipeline{display:flex;align-items:stretch;flex-wrap:wrap;gap:9px;margin:20px 0;padding:16px;background:#f1f5f1;border:1px solid var(--dem-line);border-radius:15px}
.pipeline .step{flex:1 1 145px;min-width:130px;padding:15px!important;background:#fff;border:1px solid #d8e4da;border-radius:11px}
.pipeline .step b,.pipeline .step strong{display:block;color:#294d37;margin-bottom:5px}
.pipeline .step small{display:block;color:#65756a;line-height:1.5}
.pipeline .chev{align-self:center;color:#789681;font-size:20px;font-weight:800}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px}
.section-head{display:flex;align-items:flex-end;justify-content:space-between;gap:18px;margin:26px 0 15px}
.section-head h2{margin:0!important}.section-head p{color:var(--dem-muted);max-width:60ch}
.foot,.footer{margin-top:30px;padding:18px 0;border-top:1px solid var(--dem-line);color:#7b8980;font-size:12px}
.back{display:inline-flex;align-items:center;gap:7px;margin:8px 0;color:#315b45!important;font-weight:800;text-decoration:none}
button,.btn,.button{cursor:pointer}
button:not(.dem-menu-toggle){font-family:inherit}
details{border:1px solid var(--dem-line);border-radius:12px;padding:12px 15px;background:#fff}
details+details{margin-top:10px}
summary{cursor:pointer;font-weight:750;color:#294d37}
blockquote{margin:18px 0;padding:14px 18px;border-left:4px solid #789681;background:#f1f6f2;border-radius:0 10px 10px 0;color:#46564b}
table{display:block;max-width:100%;overflow-x:auto;white-space:normal}
table th{white-space:nowrap}
img,figure{max-width:100%}
figure{margin:20px 0}
@media(max-width:700px){
 .two{grid-template-columns:1fr}
 .section-head{display:block}
 .section-head p{margin:8px 0 0}
 .pipeline .chev{display:none}
 .diagram{grid-template-columns:1fr}
 .section{padding:17px!important}
}
`;


/* Special layouts used by case studies, self-checks and SQL practice */
style.textContent += `
.panel,.case,.question,.answer,.takeaway-item{
 background:#fff!important;border:1px solid var(--dem-line)!important;border-radius:14px!important;
 box-shadow:var(--dem-shadow)!important;padding:clamp(16px,2vw,22px)!important;
}
.case+.case,.question+.question,.answer+.answer{margin-top:13px}
.question{position:relative;border-left:4px solid #789681!important}
.answer{background:#f5f8f5!important;border-left:4px solid #6e9678!important}
.takeaway{padding:18px 20px!important;border:1px solid #dce8de!important;border-radius:15px!important;background:linear-gradient(135deg,#f6faf6,#edf4ee)!important}
.takeaway-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:12px}
.takeaway-item{padding:16px!important}
.hero-meta{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}
.toolbar{display:flex;align-items:center;flex-wrap:wrap;gap:9px;margin:14px 0}
.flow{display:flex;align-items:stretch;flex-wrap:wrap;gap:10px;margin:18px 0}
.flow>*{flex:1 1 160px}
.mini-table{max-width:100%;overflow-x:auto;border:1px solid var(--dem-line);border-radius:11px;background:#fff}
.mini-table table{margin:0;border:0}
.conclusion{margin:22px 0;padding:20px;border:1px solid #d4e3d6;border-radius:15px;background:#edf5ee}
.conclusion h2,.conclusion h3{margin-top:0!important;color:#294d37!important}
.chevron{color:#789681;font-size:20px;font-weight:850}
.intro{font-size:16px;line-height:1.75}
ul,ol{padding-left:1.45em}
li+li{margin-top:5px}
@media(max-width:650px){.flow{display:grid;grid-template-columns:1fr}.hero-meta{gap:6px}}
`;

document.head.appendChild(style);
document.body.insertBefore(aside,document.body.firstChild);
document.body.appendChild(toggle);document.body.appendChild(overlay);
const close=()=>{document.body.classList.remove('dem-sidebar-open');toggle.setAttribute('aria-expanded','false')};
toggle.addEventListener('click',()=>{const open=document.body.classList.toggle('dem-sidebar-open');toggle.setAttribute('aria-expanded',String(open))});
overlay.addEventListener('click',close);
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
const search=document.getElementById('dem-nav-search');
search.addEventListener('input',()=>{
 const q=search.value.trim().toLowerCase();
 document.querySelectorAll('.dem-nav-module').forEach(mod=>{
  let visible=false;
  mod.querySelectorAll('.dem-nav-lesson').forEach(lesson=>{
   const title=lesson.querySelector('.dem-nav-lesson-title').textContent.toLowerCase();
   let match=!q||title.includes(q);
   lesson.querySelectorAll('.dem-nav-link').forEach(a=>{const yes=!q||a.dataset.navSearch.includes(q);a.hidden=!yes;if(yes)match=true});
   lesson.hidden=!match;if(match)visible=true;
  });
  mod.hidden=!!q&&!visible;
 });
});

const pathNow=decodeURI(location.pathname).replace(/\\/g,'/');
const diagramMap={"Module_5_Python_Data_Work/01_files":"5-5-1.svg","Module_5_Python_Data_Work/02_datetime":"5-5-2.svg","Module_5_Python_Data_Work/03_regex":"5-5-3.svg","Module_5_Python_Data_Work/04_api":"5-5-4.svg","Module_5_Python_Data_Work/05_pandas":"5-5-5.svg","Module_5_Python_Data_Work/06_data_cleaning":"5-5-6.svg","Module_5_Python_Data_Work/07_logging":"5-5-7.svg","Module_6_PostgreSQL_Modeling/01_postgresql":"6-6-1.svg","Module_6_PostgreSQL_Modeling/02_relationships":"m6-2.svg","Module_6_PostgreSQL_Modeling/03_normalization":"m6-3.svg","Module_6_PostgreSQL_Modeling/04_indexes_transactions":"m6-4.svg","Module_6_PostgreSQL_Modeling/05_query_optimization":"m6-5.svg","Module_6_PostgreSQL_Modeling/06_analytical_model":"m6-6.svg","Module_7_ETL_Pipelines/01_pipeline_basics":"m7-1.svg","Module_7_ETL_Pipelines/02_etl_elt":"m7-2.svg","Module_7_ETL_Pipelines/03_extract":"m7-3.svg","Module_7_ETL_Pipelines/04_transform":"m7-4.svg","Module_7_ETL_Pipelines/05_load":"m7-5.svg","Module_7_ETL_Pipelines/06_reliability":"m7-6.svg","Module_7_ETL_Pipelines/07_first_etl_project":"m7-7.svg","Module_8_Docker/01_containerization":"m8-1.svg","Module_8_Docker/02_docker_basics":"m8-2.svg","Module_8_Docker/03_docker_commands":"m8-3.svg","Module_8_Docker/04_dockerfile":"m8-4.svg","Module_8_Docker/05_volumes_networks":"m8-5.svg","Module_8_Docker/06_compose":"m8-6.svg","Module_8_Docker/07_docker_etl_project":"m8-7.svg","Module_9_Spark/01_spark":"m9-1.svg","Module_9_Spark/02_spark":"m9-2.svg","Module_9_Spark/03_spark":"m9-3.svg","Module_9_Spark/04_spark":"m9-4.svg","Module_9_Spark/05_spark":"m9-5.svg","Module_9_Spark/06_spark":"m9-6.svg","Module_9_Spark/07_spark":"m9-7.svg","Module_9_Spark/08_spark":"m9-8.svg","Module_10_Data_Quality/01_quality":"m10-1.svg","Module_10_Data_Quality/02_validation":"m10-2.svg","Module_10_Data_Quality/03_pytest":"m10-3.svg","Module_10_Data_Quality/04_etl_tests":"m10-4.svg","Module_10_Data_Quality/05_logging":"m10-5.svg","Module_11_Airflow/01_orchestration":"m11-1.svg","Module_11_Airflow/02_architecture":"m11-2.svg","Module_11_Airflow/03_dag":"m11-3.svg","Module_11_Airflow/04_schedule":"m11-4.svg","Module_11_Airflow/05_features":"m11-5.svg","Module_11_Airflow/06_errors":"m11-6.svg","Module_11_Airflow/07_integration":"m11-7.svg","Module_11_Airflow/08_airflow_docker":"m11-8.svg","Module_12_Final_Project/01_planning":"m12-1.svg","Module_12_Final_Project/02_extract":"m12-2.svg","Module_12_Final_Project/03_transform":"m12-3.svg","Module_12_Final_Project/04_quality":"m12-4.svg","Module_12_Final_Project/05_airflow":"m12-5.svg","Module_12_Final_Project/06_docker":"m12-6.svg","Module_12_Final_Project/07_documentation":"m12-7.svg"};
const lessonMatch=pathNow.match(/(Module_\d+_[^/]+\/\d{2}_[a-z0-9_]+)_(?:homework|solution)\.html$/i);
if(lessonMatch){
 const diagram=diagramMap[lessonMatch[1]];
 if(diagram){
  const figure=document.createElement('figure');
  figure.className='dem-lesson-diagram-wrap';
  const img=document.createElement('img');
  img.className='dem-lesson-diagram';
  img.src='https://raw.githubusercontent.com/data-pipeline-dev/de-learning-path/main/assets/lesson-diagrams/'+diagram;
  img.alt='Візуальна схема до уроку '+lessonMatch[1].split('/')[1].replace(/_/g,' ');
  img.loading='lazy';
  figure.appendChild(img);
  const main=document.querySelector('main.wrap, .wrap, main')||document.body;
  const hero=main.querySelector('.hero, header');
  if(hero)hero.insertAdjacentElement('afterend',figure);else main.insertBefore(figure,main.firstChild);
 }
}

const diagramStyle=document.createElement('style');
diagramStyle.textContent='.dem-lesson-diagram-wrap{margin:18px 0 24px;padding:0;border:1px solid #dce5de;border-radius:18px;overflow:hidden;background:#f3f6f3;box-shadow:0 8px 24px rgba(32,52,39,.06)}.dem-lesson-diagram{display:block;width:100%;height:auto;max-width:100%}';
document.head.appendChild(diagramStyle);

document.querySelectorAll('.dem-nav-link').forEach(a=>{
 if(!a.target&&pathNow.endsWith('/'+a.dataset.path)){a.classList.add('dem-active');a.setAttribute('aria-current','page')}
});
document.querySelectorAll('.dem-nav-module').forEach(mod=>{if(mod.querySelector('.dem-active'))mod.open=true});

/* Shared portal header and reading progress for every course page */
const portalBar=document.createElement('div');
portalBar.className='dem-portal-bar';
const portalTitle=(document.title||'Навчальний портал').replace(/\s*[—|·].*$/,'').trim();
portalBar.innerHTML='<div class="dem-portal-crumb"><a href="'+esc(root+'index.html')+'">Навчальний портал</a><span>／</span><span>'+esc(portalTitle)+'</span></div><div class="dem-portal-actions"><a href="https://app.notion.com/p/40b2777810fb809f85f6c4719e14ed46" target="_blank" rel="noopener">Програма курсу ↗</a><a href="https://github.com/data-pipeline-dev/de-learning-path" target="_blank" rel="noopener">GitHub ↗</a></div>';
document.body.insertBefore(portalBar,document.body.firstChild);
const readingProgress=document.createElement('div');
readingProgress.className='dem-reading-progress';
readingProgress.innerHTML='<span></span>';
document.body.appendChild(readingProgress);
const readingFill=readingProgress.firstElementChild;
const updateReadingProgress=()=>{
 const doc=document.documentElement;
 const max=doc.scrollHeight-doc.clientHeight;
 readingFill.style.width=(max>0?Math.min(100,Math.max(0,doc.scrollTop/max*100)):0)+'%';
};
window.addEventListener('scroll',updateReadingProgress,{passive:true});
window.addEventListener('resize',updateReadingProgress);
updateReadingProgress();
const portalStyle=document.createElement('style');
portalStyle.textContent=
'.dem-portal-bar{position:sticky;top:0;z-index:9000;min-height:54px;margin:0 0 22px;padding:0 clamp(18px,3vw,42px);display:flex;align-items:center;justify-content:space-between;gap:18px;background:rgba(255,255,255,.9);border-bottom:1px solid #dce5de;backdrop-filter:blur(14px);font:13px/1.4 Inter,"Segoe UI",Arial,sans-serif}'+
'.dem-portal-crumb{display:flex;align-items:center;gap:10px;min-width:0;color:#64736a}.dem-portal-crumb a{font-weight:800;text-decoration:none;color:#315b45!important;white-space:nowrap}.dem-portal-crumb span:last-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#53645a}'+
'.dem-portal-actions{display:flex;gap:18px;flex-shrink:0}.dem-portal-actions a{font-size:12px;color:#53645a!important;text-decoration:none;font-weight:700}.dem-portal-actions a:hover{color:#244735!important}'+
'.dem-reading-progress{position:fixed;z-index:10003;top:0;left:292px;right:0;height:3px;background:transparent;pointer-events:none}.dem-reading-progress span{display:block;width:0;height:100%;background:#789681;transition:width .08s linear}'+
'@media(max-width:850px){.dem-portal-bar{margin:0 0 18px;padding:0 16px 0 154px;min-height:56px}.dem-portal-actions{gap:10px}.dem-portal-actions a{font-size:11px}.dem-reading-progress{left:0}}'+
'@media(max-width:520px){.dem-portal-bar{padding-right:10px}.dem-portal-actions a:first-child{display:none}.dem-portal-crumb{font-size:11px}}';
document.head.appendChild(portalStyle);

})();