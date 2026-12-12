# -*- coding: utf-8 -*-
import csv
from pathlib import Path

root = Path(__file__).resolve().parent


def write(name, rows):
    path = root / name
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerows(rows)


write("person-register.csv", [
    ["person_id","preferred_label","living_status","names_as_written","normalized_name_variants","birth_estimate","death_estimate","places","historical_jurisdictions","relatives_as_reported","occupation_or_status","confession_or_community_as_recorded","source_artifact_ids","candidate_status","merge_or_split_rationale","notes"],
    ["P-0001","Владислава Брониславовна Горид (мать дедушки)","deceased","Владислава Брониславовна; дев. Горид; Щербинская","Władysława Bronisławówna; Horyd — исследовательское чтение, не запись о ней","около 1906 (семья)","1957 (семья, дело 09_Генеалогия)","позднее хозяйство мужа в Вячкойнях, приход Жупраны","если родилась около 1906 в этом крае: Российская империя, Виленская губерния, Ошмянский уезд","мать P-0002; отец по отчеству P-0003; муж Витольд Щербинский","","","A-0001","основной","Не слита с P-0004","Девичья фамилия со слов. Место рождения не названо"],
    ["P-0002","Фелиция (мать Владиславы)","deceased","Фелиция","Felicja","","","","","дочь P-0001","","","A-0001","основной","","Фамилия и годы не названы. Её отец не найден"],
    ["P-0003","Бронислав (отец Владиславы по отчеству)","deceased","(по отчеству Брониславовна)","Bronisław","","","","","дочь P-0001","","","A-0001","гипотеза","Только из отчества. Не слит с Антоном Горыдом из Олькевич","Фамилия документом не названа. Его отец не найден"],
    ["P-0004","Władysława Horydówna (Зиновщизна 1926)","deceased","Władysława Horydówna; индекс: Władysława Horyd","Владислава Горыдувна","школьный лист 1926, год рождения не написан","","Zienowszczyzna, powiat oszmiański","1926: Польша, województwo wileńskie, powiat oszmiański","на том же листе: Michał Horyd, Apolonia Horydówna, Soter Horyd, Franciszka Horydówna","ученица школы powszechna","","A-0002","отдельный кандидат","Не слита с P-0001: лист школьный, форма Horydówna значит незамужняя дочь. При рождении около 1906 матери дедушки в 1926 было бы около 20 лет","Чтение по скану листа"],
    ["P-0005","Michał Horyd (Зиновщизна 1926)","deceased","Horyd Michał; индекс: Michał Horyd","Михал Горыд","","","Zienowszczyzna","1926: Польша, Виленское воеводство, Ошмянский повет","","ученик того же листа","","A-0002","упомянут","Не слит с Михалом-осадником P-0012",""],
    ["P-0006","Apolonia Horydówna (Зиновщизна 1926)","deceased","Horydówna Apolonja; индекс: Apolonia Horyd","Аполония Горыдувна","","","Zienowszczyzna","1926: Польша, Виленское воеводство, Ошмянский повет","","","","A-0002","упомянута","",""],
    ["P-0007","Soter Horyd (Зиновщизна 1926)","deceased","Soter Horyd","Сотер Горыд","","","Zienowszczyzna","1926: Польша, Виленское воеводство, Ошмянский повет","","","","A-0002","упомянут","",""],
    ["P-0008","Franciszka Horydówna (Зиновщизна 1926)","deceased","Franciszka Horydówna; индекс: Franciszka Horyd","Францишка Горыдувна","","","Zienowszczyzna","1926: Польша, Виленское воеводство, Ошмянский повет","","","","A-0002","упомянута","",""],
    ["P-0009","Antoni Horyd (опекун школы в Олькевичах)","deceased","Antoni Horyd; в карточке сайта поле опекуна прочитано как Hoiyd A.","Антон Горыд","","","Olkiewicze, powiat oszmiański","1926: Польша, Виленское воеводство, Ошмянский повет","опекун одноклассной школы","опекун школы","","A-0003","отдельный кандидат","Взрослый. Не слит с P-0003","Подпись в графе опекуна, не в списке учеников"],
    ["P-0010","Helena Horydówna (Войневичи 1926)","deceased","Helena Horydówna; индекс: Helena Horyd","Елена Горыдувна","","","Wojniewicze, powiat oszmiański","1926: Польша, Виленское воеводство, Ошмянский повет","","ученица","","A-0004","упомянута","",""],
    ["P-0011","Karolina Horyd (мать детей Пясецких в Жупранах)","deceased","Karolina Horyd; во второй строке индекса: Goryd Horyd?","Каролина Горыд","дети в индексе 1847 и 1854","","Żuprany","середина XIX в.: Российская империя, Виленская губерния, Ошмянский уезд; приход Жупраны","муж в индексе Bartłomiej Piasecki; дети Józef и Bartłomiej Piasecki","pracowici","","A-0007","наводка","Не предок P-0001. Дети носят фамилию отца. Строка не перепроверена по живому индексу","Крестьянский двор"],
    ["P-0012","Michał Horyd (осадник в Великой Мысе)","deceased","Horyd Michał","Михал Горыд","","","osada Wielka Mysa, gmina Krewo","межвоенная Польша, Ошмянский повет","","osadnik wojskowy","","A-0006","отдельный кандидат","Список осадников — не школьный лист P-0005","С местным родом не слит"],
])

write("artifact-register.csv", [
    ["artifact_id","captured_at","source_title","source_url_or_path","source_type","repository_or_archive","archival_reference","record_date","place_as_written","language_script","person_ids","names_as_written","summary","provenance_level","directness","originality","independence_group","legibility","access_notes","sha256","related_claim_ids","reliability_notes","status"],
    ["A-0001","2026-11-21","Ответ семьи: Владислава Брониславовна, девичья Горид, мать Фелиция, год около 1906","09_Генеалогия/Вопросы_и_ответы.md","family-memory","семья","","2026-11-21","","ru-Cyrl","P-0001;P-0002;P-0003","Горид; Брониславовна; Фелиция","Семья назвала отчество, девичью фамилию, ориентировочный год и имя матери. Место рождения и братьев не назвала","family-oral","direct","derivative","G-FAMILY","clear","","","C-0001;C-0002","Одна семейная цепочка","active"],
    ["A-0002","2026-11-21","Школьный лист Зиновщизны, том 60, страница 283","https://www.polska1926.pl/karty/17245","school-album","polska1926.pl","tom 60 strona 283","1926","Zienowszczyzna, powiat Oszmiański","pl-Latn","P-0004;P-0005;P-0006;P-0007;P-0008","Władysława Horydówna; Franciszka Horydówna; Horyd Michał; Horydówna Apolonja; Soter Horyd","Альбом школ в честь 150-летия независимости США. На листе пять носителей фамилии Horyd. Скан: sources/zienowszczyzna-1926-p283.jpg","image-of-original","direct","derivative","G-PL1926-ZIEN","clear","Скан открыт без входа","","C-0003;C-0004","Индекс сайта и чтение скана — одна запись","active"],
    ["A-0003","2026-11-21","Школьный лист Олькевич, том 61, страница 13","https://polska1926.pl/karty/17265","school-album","polska1926.pl","tom 61 strona 13","1926","Olkiewicze, powiat Oszmiański","pl-Latn","P-0009","Antoni Horyd","В графе опекуна подпись Antoni Horyd. Карточка сайта в поле опекуна даёт чтение Hoiyd A. Скан: sources/olkiewicze-1926-p013.jpg","image-of-original","direct","derivative","G-PL1926-OLK","clear","","","C-0005","Подпись читается Horyd; поле карточки искажено","active"],
    ["A-0004","2026-11-21","Школьный лист Войневич, том 61, страница 27","https://www.polska1926.pl/karty/17279","school-album","polska1926.pl","tom 61 strona 27","1926","Wojniewicze (pow. oszmiański)","pl-Latn","P-0010","Helena Horydówna","В списке учениц Helena Horydówna. Скан: sources/wojniewicze-1926-p027.jpg","image-of-original","direct","derivative","G-PL1926-WOJ","clear","","","C-0006","","active"],
    ["A-0005","2026-11-21","Сводный список шляхты Ошмянского повета, строка Horyd","https://oszmianszczyzna.pl/strona_genealogia.html","compiled-list","oszmianszczyzna.pl / Wasilij Jursza","","","Śnipowszczyzna, Wojniewicze","pl-Latn","","Horyd","Фамилия Horyd без герба и без года вывода. Имения: Сниповщизна и Войневичи. Список на 5 марта 2014, автор пишет, что он неполон","compiled-secondary","indirect","derivative","G-JURSZA","clear","","","C-0007","Не документ на конкретного предка","active"],
    ["A-0006","2026-11-21","Список военных осадников Ошмянщины, строка 29/4","https://oszmianszczyzna.pl/strona_genealogia.html","compiled-list","oszmianszczyzna.pl","","","Wielka Mysa, gmina Krewo","pl-Latn","P-0012","Horyd Michał","Michał Horyd, осадник в Великой Мысе, гмина Крево","compiled-secondary","indirect","derivative","G-JURSZA-OSAD","clear","","","C-0008","Другой перечень того же сайта","active"],
    ["A-0007","2026-11-21","Выписка индекса крещений Жупран: Каролина Horyd, мать детей Пясецких","10_Горид/sources/geneteka-horyd-zuprany-excerpt.txt","parish-index","Geneteka / НИАБ Гродно","1847 акт 119; 1854 акт 44, сыгн. 920-1/19","1847; 1854","Żuprany","pl-Latn","P-0011","Karolina Horyd; Goryd Horyd?","Две строки индекса: мать Каролина, отец детей Бартоломей Пясецкий, сословие pracowici. Живой поиск Geneteka в этот день фильтр фамилии не применил","index","indirect","derivative","G-GENETEKA-ZUP","clear","Повтор по живому индексу не выполнен","","C-0009","Наводка индекса, не прочитанный акт","active"],
])

write("claims-register.csv", [
    ["claim_id","claim_text","subject_person_ids","claim_type","artifact_ids","supporting_independence_groups","contradicting_artifact_ids","status","confidence","rationale","next_action"],
    ["C-0001","Владислава — Брониславовна, девичья фамилия со слов Горид, год рождения около 1906, мать Фелиция","P-0001;P-0002;P-0003","identity-vital","A-0001","G-FAMILY","","single-source","","Семейный ответ 2026-11-21. Место рождения не названо","Сверить фамилию и родителей по метрике или надгробию"],
    ["C-0002","Имя отца Бронислав выведено только из отчества Брониславовна","P-0003;P-0001","parentage","A-0001","G-FAMILY","","hypothesis","","Отчество называет имя отца и не доказывает запись о нём","Искать акт рождения дочери"],
    ["C-0003","В школьном листе Зиновщизны 1926 года написано Władysława Horydówna","P-0004","identity","A-0002","G-PL1926-ZIEN","","single-source","","Чтение скана и индекс сайта — одна и та же страница","Не приравнивать к P-0001 без возраста или родителей"],
    ["C-0004","На том же листе названы Michał Horyd, Apolonia Horydówna, Soter Horyd и Franciszka Horydówna","P-0005;P-0006;P-0007;P-0008","cluster","A-0002","G-PL1926-ZIEN","","single-source","","Один лист. Родство между ними листом не названо",""],
    ["C-0005","Опекун одноклассной школы в Олькевичах в 1926 году подписался Antoni Horyd","P-0009","identity-role","A-0003","G-PL1926-OLK","","single-source","","Чтение скана. Карточка сайта в поле опекуна даёт Hoiyd",""],
    ["C-0006","В школьном листе Войневич 1926 года написано Helena Horydówna","P-0010","identity","A-0004","G-PL1926-WOJ","","single-source","","Чтение скана",""],
    ["C-0007","Сводный список шляхты Ошмянского повета помещает фамилию Horyd при Сниповщизне и Войневичах, без герба и без года вывода","","surname-place","A-0005","G-JURSZA","","single-source","","Список неполон и не привязан к P-0001","Не считать род шляхетским"],
    ["C-0008","В списке военных осадников есть Michał Horyd в Великой Мысе, гмина Крево","P-0012","residence","A-0006","G-JURSZA-OSAD","","single-source","","С школьным Михалом не слит",""],
    ["C-0009","Индекс крещений Жупран называет Каролину Horyd матерью Юзефа Пясецкого (1847, акт 119) и Бартоломея Пясецкого (1854, акт 44); двор pracowici; книги в НИАБ Гродно","P-0011","parentage-index","A-0007","G-GENETEKA-ZUP","","hypothesis","","Строка прочитана из локальной выписки и не перепроверена по живому индексу и по скану акта","Открыть акты"],
    ["C-0010","P-0004 не тождественна P-0001: общих года, родителей и места нет","P-0004;P-0001","identity-split","A-0001;A-0002","G-FAMILY;G-PL1926-ZIEN","","unresolved","","Совпадают имя и вероятное написание фамилии и повет. Школьный лист 1926 года для девочки плохо стыкуется с рождением около 1906","Спросить семью и найти метрику"],
])

write("relationship-register.csv", [
    ["relationship_id","person_a_id","relationship_type","person_b_id","biological_legal_household","claim_ids","supporting_artifact_ids","contradicting_artifact_ids","independence_groups","status","confidence","rationale"],
    ["R-0001","P-0002","parent-of","P-0001","biological","C-0001","A-0001","","G-FAMILY","single-source","","Семья назвала мать: Фелиция. Фамилия матери неизвестна"],
    ["R-0002","P-0003","parent-of","P-0001","unknown","C-0002","A-0001","","G-FAMILY","hypothesis","","Только отчество Брониславовна"],
])

write("search-log.csv", [
    ["search_id","timestamp","target_person_ids","research_goal","query","language_locale","source_or_domain","filters","result_status","artifact_ids","blocker","captcha_attempts","next_step"],
    ["S-0001","2026-11-21T18:15:00+00:00","P-0001","написание фамилии и место","Horyd Żuprany OR Oszmiana OR Goryd","pl","web","","found","A-0005","","0","открыть список"],
    ["S-0002","2026-11-21T18:16:00+00:00","P-0001","индекс приходов","Geneteka getAct.php search_lastname=Horyd exac=1 w=22br","pl","geneteka.genealodzy.pl","Białoruś, exact surname","not-applied","","Сервер вернул нефильтрованную выдачу","0","повторить, когда фильтр снова применяется"],
    ["S-0003","2026-11-21T18:25:00+00:00","P-0004","школьные листы 1926","site:polska1926.pl Horyd","pl","polska1926.pl","powiat oszmiański","found","A-0002;A-0003;A-0004","","0","прочитать сканы"],
    ["S-0004","2026-11-21T18:40:00+00:00","P-0001","метрики и переписи","форма Жніва, фамилия Горид / Horyd","ru","db.zhnivo.com","","not-run","","Поиск через форму в этот заход не выполнен","0","один поиск: Горид|Горыд|Horyd и повет Ошмяны"],
    ["S-0005","2026-11-21T18:20:00+00:00","","шляхетский список и осадники","Horyd на oszmianszczyzna.pl","pl","oszmianszczyzna.pl","","found","A-0005;A-0006","","0",""],
    ["S-0006","2026-11-21T18:22:00+00:00","","чужие Гориды Варшавы","Władysław Horyd; Zygmunt Horyd","pl","pl.wikipedia.org","","excluded-other-family","","Родились в Варшаве в 1892 и 1896, родители Леон и Карль","0","не сливать"],
])
print("rewritten")
