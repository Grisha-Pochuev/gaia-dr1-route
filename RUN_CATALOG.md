# Каталог GitHub Actions по маршруту Гайи

**321 запусков** из открытого [discrete-math-workspace](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions), с сентября по 17 декабря 2026 включительно (даты в UTC). [Тот же каталог в CSV](RUN_CATALOG.csv).

Каталог собран по метаданным GitHub Actions и сопоставлен с рабочим журналом и историческим реестром проекта. Это все идентифицированные запуски выбранных серий, **не** счётчик всех вычислений проекта: локальные, MoLab/Kaggle, задания внутри матриц и нераспознанные или удалённые запуски в число не входят. Повторные попытки одного run ID не задвоены.

**Как читать:** статус GitHub — технический, не научный. `success` не означает, что найден новый маршрут. Без ссылки на проверку или пояснения строка подтверждает факт запуска, а не научный итог. Срок хранения старых артефактов мог истечь.

## С чего начать

| Запуск | Что подтверждено |
|---|---|
| [40196693947](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40196693947) | GA-EAX; совместимая сборка дала 288 843 521 |
| [42101064367](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42101064367) | B38; после восстановления одного цикла достигнуто 288 843 498 |
| [44995369373](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44995369373) | B74; подтверждённый полный тур 288 843 497 |
| [47698756492](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47698756492) | 19 равных опор; из 80 различных обходов 23 повторили 288 843 497 |
| [47959092813](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47959092813) | Синтетическое сравнение настроек; не поиск нового маршрута |
| [50159709232](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/50159709232) | Совместный A/B/C: 20 графов без сокращения; 37 с, 0 тайм-аутов |

## Полный индекс


<details>
<summary>Ранние сравнения · сентябрь (10)</summary>

| Старт (UTC) | Workflow | Запуск | Статус GitHub | Научное примечание |
|---|---|---|---|---|
| 2026-09-07 23:33:35 | `r84.yml` | [34170442660](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34170442660) | success | · |
| 2026-09-08 17:19:55 | `r84n.yml` | [34256436147](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34256436147) | success | · |
| 2026-09-09 16:24:27 | `r84q.yml` | [34376522522](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34376522522) | success | · |
| 2026-09-10 14:20:57 | `r84v.yml` | [34488458010](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34488458010) | success | · |
| 2026-09-10 15:51:00 | `r84j.yml` | [34498329776](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34498329776) | success | · |
| 2026-09-10 20:30:10 | `r84k.yml` | [34526757156](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34526757156) | success | · |
| 2026-09-11 01:45:25 | `r84l.yml` | [34551936117](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34551936117) | success | · |
| 2026-09-11 22:00:45 | `r84m.yml` | [34652059508](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34652059508) | success | · |
| 2026-09-12 12:59:03 | `r84p.yml` | [34695148615](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34695148615) | failure | · |
| 2026-09-13 14:02:14 | `r84v8.yml` | [34761499307](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/34761499307) | success | · |

</details>

<details>
<summary>Окна и склейки · октябрь–ноябрь (126)</summary>

| Старт (UTC) | Workflow | Запуск | Статус GitHub | Научное примечание |
|---|---|---|---|---|
| 2026-10-22 21:52:48 | `r85.yml` | [39860741845](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/39860741845) | success | Проверка инфраструктуры; эталон пересчитан |
| 2026-10-22 22:13:54 | `r85.yml` | [39863395307](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/39863395307) | success | Итог не установлен: выходные туры не сохранены в нужном формате |
| 2026-10-23 12:04:40 | `r85.yml` | [39950636810](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/39950636810) | failure | Контроль доставки выходов; найденные полные туры длиннее эталона |
| 2026-10-23 12:35:25 | `r85.yml` | [39954464775](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/39954464775) | success | LKH; 51 039 подзадач, подтверждённого сокращения нет |
| 2026-10-24 00:17:04 | `r85.yml` | [40044200317](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40044200317) | success | · |
| 2026-10-24 08:37:33 | `r85.yml` | [40078769108](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40078769108) | success | · |
| 2026-10-24 15:17:34 | `r85.yml` | [40106302594](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40106302594) | success | · |
| 2026-10-24 22:46:00 | `r85.yml` | [40139948658](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40139948658) | success | · |
| 2026-10-24 22:46:01 | `r85.yml` | [40139950535](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40139950535) | success | · |
| 2026-10-24 22:47:28 | `r85.yml` | [40140048245](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40140048245) | success | · |
| 2026-10-24 23:08:41 | `r85.yml` | [40141511389](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40141511389) | success | · |
| 2026-10-25 07:10:02 | `r85.yml` | [40171753764](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40171753764) | success | · |
| 2026-10-25 13:14:20 | `r85.yml` | [40196693947](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40196693947) | success | GA-EAX; совместимая сборка дала 288 843 521 |
| 2026-10-25 19:19:36 | `r85.yml` | [40225492756](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40225492756) | success | · |
| 2026-10-26 01:37:49 | `r85.yml` | [40255153872](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40255153872) | success | · |
| 2026-10-26 08:00:18 | `r85.yml` | [40289305982](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40289305982) | success | · |
| 2026-10-26 14:01:23 | `r85.yml` | [40335779475](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40335779475) | success | · |
| 2026-10-26 20:09:16 | `r85.yml` | [40393092608](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40393092608) | success | · |
| 2026-10-26 20:09:22 | `r85.yml` | [40393106467](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40393106467) | cancelled | · |
| 2026-10-26 20:09:27 | `r85.yml` | [40393120349](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40393120349) | success | · |
| 2026-10-26 20:09:32 | `r85.yml` | [40393133750](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40393133750) | cancelled | · |
| 2026-10-26 20:09:38 | `r85.yml` | [40393147598](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40393147598) | success | · |
| 2026-10-27 03:27:10 | `r85.yml` | [40444237131](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40444237131) | failure | · |
| 2026-10-27 09:43:21 | `r85.yml` | [40482934645](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40482934645) | success | · |
| 2026-10-27 18:23:30 | `r86.yml` | [40559532375](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40559532375) | success | · |
| 2026-10-28 00:22:54 | `r86.yml` | [40608390740](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40608390740) | success | · |
| 2026-10-28 06:03:31 | `r86.yml` | [40641559546](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40641559546) | success | · |
| 2026-10-28 15:12:21 | `r86.yml` | [40713572914](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40713572914) | success | · |
| 2026-10-28 20:52:18 | `r86.yml` | [40767097205](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40767097205) | success | · |
| 2026-10-29 02:32:34 | `r86.yml` | [40806968195](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40806968195) | success | · |
| 2026-10-29 08:12:26 | `r86.yml` | [40840483647](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40840483647) | success | · |
| 2026-10-29 13:52:27 | `r86.yml` | [40885967453](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40885967453) | success | · |
| 2026-10-29 19:30:28 | `r86.yml` | [40940698157](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40940698157) | success | · |
| 2026-10-30 01:19:23 | `r86.yml` | [40985142475](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/40985142475) | failure | · |
| 2026-10-30 07:15:07 | `r86.yml` | [41018934791](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41018934791) | success | · |
| 2026-10-30 13:08:21 | `r86.yml` | [41060746337](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41060746337) | success | · |
| 2026-10-30 18:57:01 | `r86.yml` | [41111196740](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41111196740) | success | · |
| 2026-10-31 00:39:34 | `r86.yml` | [41151353986](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41151353986) | success | · |
| 2026-10-31 06:24:51 | `r86.yml` | [41176498378](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41176498378) | success | · |
| 2026-10-31 12:05:44 | `r86.yml` | [41199577559](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41199577559) | success | · |
| 2026-10-31 17:50:54 | `r86.yml` | [41226502639](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41226502639) | success | · |
| 2026-10-31 23:37:49 | `r86.yml` | [41253330993](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41253330993) | success | · |
| 2026-11-01 05:25:27 | `r86.yml` | [41276892387](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41276892387) | success | · |
| 2026-11-01 11:20:17 | `r86.yml` | [41301442356](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41301442356) | success | · |
| 2026-11-01 17:08:16 | `r86.yml` | [41329904742](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41329904742) | success | · |
| 2026-11-01 22:57:45 | `r86.yml` | [41359712347](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41359712347) | success | · |
| 2026-11-02 04:38:56 | `r86.yml` | [41389633924](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41389633924) | success | · |
| 2026-11-02 10:26:02 | `r86.yml` | [41428768603](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41428768603) | success | · |
| 2026-11-02 16:06:00 | `r86.yml` | [41478119068](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41478119068) | success | · |
| 2026-11-02 21:58:29 | `r86.yml` | [41533156160](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41533156160) | success | · |
| 2026-11-03 03:40:29 | `r86.yml` | [41573602308](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41573602308) | success | · |
| 2026-11-03 09:28:33 | `r86.yml` | [41611315326](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41611315326) | success | · |
| 2026-11-03 15:19:08 | `r86.yml` | [41662628946](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41662628946) | success | · |
| 2026-11-03 20:59:38 | `r86.yml` | [41717644692](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41717644692) | success | · |
| 2026-11-04 02:39:39 | `r86.yml` | [41762188840](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41762188840) | success | · |
| 2026-11-04 08:30:31 | `r86.yml` | [41800034330](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41800034330) | success | · |
| 2026-11-04 14:24:15 | `r86.yml` | [41847202457](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41847202457) | success | · |
| 2026-11-04 20:15:37 | `r86.yml` | [41904892622](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41904892622) | success | · |
| 2026-11-05 02:08:40 | `r86.yml` | [41953236784](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41953236784) | failure | · |
| 2026-11-05 07:59:35 | `r86.yml` | [41991105524](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/41991105524) | success | · |
| 2026-11-05 13:58:54 | `r86.yml` | [42040608629](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42040608629) | success | · |
| 2026-11-05 20:11:37 | `r86.yml` | [42101064367](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42101064367) | success | B38; после восстановления одного цикла достигнуто 288 843 498 |
| 2026-11-06 02:08:43 | `r86.yml` | [42148421681](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42148421681) | success | · |
| 2026-11-06 08:18:35 | `r86.yml` | [42186746187](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42186746187) | success | · |
| 2026-11-06 14:19:00 | `r86.yml` | [42232825873](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42232825873) | success | · |
| 2026-11-07 09:58:04 | `r86.yml` | [42361916596](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42361916596) | success | · |
| 2026-11-07 16:11:07 | `r86.yml` | [42389998231](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42389998231) | success | · |
| 2026-11-07 21:56:11 | `r86.yml` | [42418202498](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42418202498) | success | · |
| 2026-11-08 03:52:14 | `r86.yml` | [42444484081](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42444484081) | success | · |
| 2026-11-08 09:43:31 | `r86.yml` | [42468387575](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42468387575) | success | · |
| 2026-11-08 12:15:23 | `r86.yml` | [42479369550](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42479369550) | success | · |
| 2026-11-08 18:08:17 | `r86.yml` | [42508450312](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42508450312) | success | · |
| 2026-11-09 01:32:02 | `r86.yml` | [42546059056](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42546059056) | success | · |
| 2026-11-09 07:25:44 | `r86.yml` | [42579281235](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42579281235) | success | · |
| 2026-11-09 13:17:44 | `r86.yml` | [42624213587](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42624213587) | success | · |
| 2026-11-09 20:39:22 | `r86.yml` | [42695036335](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42695036335) | success | · |
| 2026-11-10 02:42:00 | `r86.yml` | [42744534732](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42744534732) | success | · |
| 2026-11-10 14:04:51 | `r86.yml` | [42830492092](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42830492092) | success | · |
| 2026-11-10 21:30:29 | `r86.yml` | [42905702593](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42905702593) | success | · |
| 2026-11-11 04:58:09 | `r86.yml` | [42962622500](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/42962622500) | success | · |
| 2026-11-11 11:10:54 | `r86.yml` | [43009790053](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43009790053) | success | · |
| 2026-11-11 17:34:04 | `r86.yml` | [43069409811](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43069409811) | success | · |
| 2026-11-11 23:43:21 | `r86.yml` | [43121977621](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43121977621) | success | · |
| 2026-11-12 06:11:29 | `r86.yml` | [43166392598](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43166392598) | success | · |
| 2026-11-12 12:28:27 | `r86.yml` | [43218200330](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43218200330) | success | · |
| 2026-11-13 14:14:37 | `r86.yml` | [43440866862](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43440866862) | success | · |
| 2026-11-13 22:13:44 | `r86.yml` | [43517531604](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43517531604) | success | · |
| 2026-11-13 22:34:18 | `r86.yml` | [43520356668](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43520356668) | success | · |
| 2026-11-14 05:18:01 | `r86.yml` | [43560854108](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43560854108) | success | · |
| 2026-11-14 11:59:19 | `r86.yml` | [43592577008](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43592577008) | success | · |
| 2026-11-14 17:58:40 | `r86.yml` | [43623996431](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43623996431) | success | · |
| 2026-11-15 01:12:44 | `r86.yml` | [43661995335](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43661995335) | success | · |
| 2026-11-15 07:11:11 | `r86.yml` | [43688803662](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43688803662) | success | · |
| 2026-11-15 13:14:02 | `r86.yml` | [43717921710](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43717921710) | success | · |
| 2026-11-15 20:26:52 | `p01.yml` | [43758119476](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43758119476) | success | · |
| 2026-11-15 20:38:34 | `p03.yml` | [43759222669](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43759222669) | failure | · |
| 2026-11-15 20:58:40 | `p04.yml` | [43761038248](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43761038248) | success | · |
| 2026-11-16 02:26:38 | `p06.yml` | [43792193797](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43792193797) | success | · |
| 2026-11-16 02:43:24 | `p07.yml` | [43793874816](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43793874816) | success | · |
| 2026-11-16 08:08:12 | `p08.yml` | [43828834765](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43828834765) | success | · |
| 2026-11-16 14:08:01 | `p09.yml` | [43882564637](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43882564637) | success | · |
| 2026-11-16 14:23:16 | `p10.yml` | [43885175878](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43885175878) | success | · |
| 2026-11-16 20:55:17 | `p11.yml` | [43954725418](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43954725418) | success | · |
| 2026-11-16 21:24:53 | `p12.yml` | [43959844209](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/43959844209) | success | · |
| 2026-11-17 04:09:49 | `p14.yml` | [44015236802](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44015236802) | success | · |
| 2026-11-17 04:24:33 | `p15.yml` | [44016972185](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44016972185) | success | · |
| 2026-11-19 03:47:57 | `p16f.yml` | [44453930714](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44453930714) | failure | · |
| 2026-11-19 04:01:27 | `p16f.yml` | [44455422621](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44455422621) | success | · |
| 2026-11-19 04:20:52 | `p16.yml` | [44457689136](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44457689136) | success | · |
| 2026-11-19 10:56:10 | `r86.yml` | [44510218100](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44510218100) | success | · |
| 2026-11-19 17:07:38 | `r86.yml` | [44573750488](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44573750488) | success | · |
| 2026-11-19 23:03:36 | `r86.yml` | [44634287663](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44634287663) | success | · |
| 2026-11-21 18:45:41 | `r86.yml` | [44937272795](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44937272795) | success | · |
| 2026-11-22 00:47:59 | `r86.yml` | [44968373910](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44968373910) | success | · |
| 2026-11-22 06:48:17 | `r86.yml` | [44995369373](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/44995369373) | failure | B74; подтверждённый полный тур 288 843 497 |
| 2026-11-22 12:49:14 | `r86.yml` | [45024248713](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45024248713) | success | · |
| 2026-11-22 18:50:10 | `r86.yml` | [45057313255](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45057313255) | success | · |
| 2026-11-23 01:12:06 | `r86.yml` | [45093191338](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45093191338) | success | · |
| 2026-11-23 07:13:22 | `r86.yml` | [45129521397](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45129521397) | success | · |
| 2026-11-23 13:14:17 | `r86.yml` | [45181923951](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45181923951) | success | · |
| 2026-11-23 19:15:58 | `r86.yml` | [45247111252](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45247111252) | success | · |
| 2026-11-24 01:18:32 | `r86.yml` | [45304065541](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45304065541) | success | · |
| 2026-11-24 07:20:25 | `r86.yml` | [45347227468](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45347227468) | success | · |
| 2026-11-24 13:29:24 | `r86.yml` | [45403945229](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45403945229) | failure | · |
| 2026-11-24 22:04:24 | `r86.yml` | [45497357624](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45497357624) | success | · |
| 2026-11-25 07:11:35 | `r86.yml` | [45566209626](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/45566209626) | cancelled | · |

</details>

<details>
<summary>Графовые и матричные эксперименты · конец ноября–начало декабря (134)</summary>

| Старт (UTC) | Workflow | Запуск | Статус GitHub | Научное примечание |
|---|---|---|---|---|
| 2026-11-27 20:24:57 | `r56.yml` | [46063473042](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46063473042) | success | · |
| 2026-11-28 18:15:14 | `q57.yml` | [46174837507](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46174837507) | success | · |
| 2026-11-29 01:01:41 | `r58.yml` | [46209221156](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46209221156) | success | · |
| 2026-11-29 10:59:33 | `r59.yml` | [46254983120](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46254983120) | success | · |
| 2026-11-29 16:53:56 | `r60.yml` | [46286559039](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46286559039) | success | · |
| 2026-11-29 22:37:22 | `r61.yml` | [46318815515](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46318815515) | success | · |
| 2026-11-30 04:53:33 | `r63.yml` | [46356077754](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46356077754) | success | · |
| 2026-11-30 05:05:45 | `r64.yml` | [46357316609](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46357316609) | success | · |
| 2026-11-30 05:12:16 | `r65.yml` | [46358003314](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46358003314) | success | · |
| 2026-11-30 05:24:42 | `r66.yml` | [46359396464](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46359396464) | success | · |
| 2026-11-30 05:37:22 | `r67.yml` | [46360817014](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46360817014) | success | · |
| 2026-11-30 05:55:44 | `r68.yml` | [46362835743](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46362835743) | success | · |
| 2026-11-30 06:08:43 | `r69.yml` | [46364279773](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46364279773) | success | · |
| 2026-11-30 06:24:29 | `r70.yml` | [46366097708](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46366097708) | success | · |
| 2026-11-30 06:41:53 | `r71.yml` | [46368187918](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46368187918) | success | · |
| 2026-11-30 07:02:21 | `r72.yml` | [46370706622](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46370706622) | success | · |
| 2026-11-30 07:18:33 | `r73.yml` | [46372719730](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46372719730) | success | · |
| 2026-11-30 07:35:29 | `r74.yml` | [46374893815](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46374893815) | success | · |
| 2026-11-30 07:46:52 | `r75.yml` | [46376365223](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46376365223) | success | · |
| 2026-11-30 08:01:38 | `r76.yml` | [46378242020](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46378242020) | success | · |
| 2026-11-30 08:17:05 | `r77.yml` | [46380364090](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46380364090) | success | · |
| 2026-11-30 08:32:25 | `r78.yml` | [46382575258](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46382575258) | success | · |
| 2026-11-30 08:53:13 | `r79.yml` | [46385529156](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46385529156) | success | · |
| 2026-11-30 09:06:07 | `r80.yml` | [46387400555](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46387400555) | success | · |
| 2026-11-30 09:11:59 | `r81.yml` | [46388283465](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46388283465) | success | · |
| 2026-11-30 09:21:23 | `r82.yml` | [46389727564](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46389727564) | success | · |
| 2026-11-30 09:35:22 | `r83.yml` | [46391950784](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46391950784) | success | · |
| 2026-11-30 09:55:07 | `r84.yml` | [46395051783](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46395051783) | success | · |
| 2026-11-30 10:07:29 | `r85.yml` | [46397000979](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46397000979) | success | · |
| 2026-11-30 10:10:57 | `r86.yml` | [46397560045](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46397560045) | success | · |
| 2026-11-30 10:22:50 | `r87.yml` | [46399440631](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46399440631) | success | · |
| 2026-11-30 10:33:25 | `r88.yml` | [46401105616](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46401105616) | success | · |
| 2026-11-30 10:43:59 | `r89.yml` | [46402733212](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46402733212) | success | · |
| 2026-11-30 11:11:10 | `r90.yml` | [46406931909](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46406931909) | success | · |
| 2026-11-30 11:18:40 | `r91.yml` | [46408122250](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46408122250) | success | · |
| 2026-11-30 11:23:44 | `r92.yml` | [46408923290](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46408923290) | success | · |
| 2026-11-30 11:37:50 | `r93.yml` | [46411087018](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46411087018) | success | · |
| 2026-11-30 11:43:14 | `r94.yml` | [46411888218](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46411888218) | success | · |
| 2026-11-30 11:59:43 | `r95.yml` | [46414344718](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46414344718) | success | · |
| 2026-11-30 12:04:35 | `r96.yml` | [46415111836](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46415111836) | success | · |
| 2026-11-30 12:19:13 | `r97.yml` | [46417474853](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46417474853) | success | · |
| 2026-11-30 12:27:56 | `r98.yml` | [46418890158](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46418890158) | success | · |
| 2026-11-30 12:41:47 | `r99.yml` | [46421096550](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46421096550) | success | · |
| 2026-11-30 12:54:33 | `r100.yml` | [46423128660](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46423128660) | success | · |
| 2026-11-30 12:59:08 | `r101.yml` | [46423841723](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46423841723) | success | · |
| 2026-11-30 13:13:02 | `r102.yml` | [46426149033](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46426149033) | success | · |
| 2026-11-30 13:24:11 | `r103.yml` | [46428024859](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46428024859) | success | · |
| 2026-11-30 13:42:52 | `r104.yml` | [46431182461](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46431182461) | success | · |
| 2026-11-30 13:54:20 | `r105.yml` | [46433157329](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46433157329) | success | · |
| 2026-11-30 14:05:39 | `r106.yml` | [46435140991](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46435140991) | success | · |
| 2026-11-30 14:16:22 | `r107.yml` | [46437103532](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46437103532) | success | · |
| 2026-11-30 14:27:39 | `r108.yml` | [46439187633](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46439187633) | success | · |
| 2026-11-30 14:44:58 | `r109.yml` | [46442414062](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46442414062) | success | · |
| 2026-11-30 14:56:01 | `r110.yml` | [46444460354](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46444460354) | success | · |
| 2026-11-30 15:05:56 | `r111.yml` | [46446343031](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46446343031) | success | · |
| 2026-11-30 15:17:56 | `r112.yml` | [46448688400](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46448688400) | success | · |
| 2026-11-30 15:21:07 | `r113.yml` | [46449301222](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46449301222) | success | · |
| 2026-11-30 15:35:31 | `r114.yml` | [46452082140](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46452082140) | success | · |
| 2026-11-30 15:55:07 | `r115.yml` | [46455813061](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46455813061) | success | · |
| 2026-11-30 16:15:33 | `r116.yml` | [46459786157](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46459786157) | success | · |
| 2026-11-30 16:32:27 | `r117.yml` | [46463065083](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46463065083) | success | · |
| 2026-11-30 16:44:01 | `r118.yml` | [46465259764](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46465259764) | success | · |
| 2026-11-30 16:54:32 | `r119.yml` | [46467260051](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46467260051) | success | · |
| 2026-11-30 17:12:58 | `r121.yml` | [46470777498](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46470777498) | success | · |
| 2026-11-30 17:24:42 | `r122.yml` | [46473008174](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46473008174) | success | · |
| 2026-11-30 17:41:14 | `r123.yml` | [46476067079](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46476067079) | success | · |
| 2026-11-30 17:51:49 | `r124.yml` | [46477996571](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46477996571) | success | · |
| 2026-11-30 18:08:55 | `r126.yml` | [46481096427](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46481096427) | success | · |
| 2026-11-30 18:25:02 | `r130.yml` | [46484041440](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46484041440) | success | · |
| 2026-11-30 19:24:00 | `r138.yml` | [46494780541](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46494780541) | success | · |
| 2026-11-30 19:42:47 | `r140.yml` | [46498214617](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46498214617) | success | · |
| 2026-11-30 20:03:45 | `r141.yml` | [46501993223](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46501993223) | success | · |
| 2026-11-30 20:25:59 | `r142.yml` | [46506039800](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46506039800) | success | · |
| 2026-11-30 20:50:21 | `r143.yml` | [46510344432](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46510344432) | success | · |
| 2026-11-30 21:05:31 | `r144.yml` | [46513004284](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46513004284) | success | · |
| 2026-11-30 21:23:02 | `r145.yml` | [46516148348](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46516148348) | success | · |
| 2026-11-30 21:46:04 | `r147.yml` | [46520166322](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46520166322) | success | · |
| 2026-11-30 22:05:48 | `r149.yml` | [46523550940](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46523550940) | success | · |
| 2026-11-30 22:23:44 | `r150.yml` | [46526636594](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46526636594) | success | · |
| 2026-11-30 22:48:55 | `r151.yml` | [46530773439](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46530773439) | success | · |
| 2026-11-30 23:18:33 | `r152.yml` | [46535434010](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46535434010) | success | · |
| 2026-12-02 04:26:21 | `r153.yml` | [46809850639](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46809850639) | success | · |
| 2026-12-02 04:36:38 | `r154.yml` | [46811099884](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46811099884) | success | · |
| 2026-12-02 04:51:05 | `r155.yml` | [46812811041](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46812811041) | success | · |
| 2026-12-02 05:02:34 | `r156.yml` | [46814197052](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46814197052) | success | · |
| 2026-12-02 05:13:47 | `r157.yml` | [46815561674](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46815561674) | failure | · |
| 2026-12-02 05:15:30 | `r157.yml` | [46815778933](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46815778933) | success | · |
| 2026-12-02 06:09:57 | `r159.yml` | [46822497775](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46822497775) | success | · |
| 2026-12-02 06:27:15 | `r160.yml` | [46824747745](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46824747745) | success | · |
| 2026-12-02 06:38:23 | `r161.yml` | [46826216403](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46826216403) | success | · |
| 2026-12-02 06:52:22 | `r162.yml` | [46828048659](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46828048659) | success | · |
| 2026-12-02 07:12:34 | `r163.yml` | [46830776359](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46830776359) | success | · |
| 2026-12-02 07:20:44 | `r164.yml` | [46831880800](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46831880800) | success | · |
| 2026-12-02 07:35:56 | `r165.yml` | [46833972176](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46833972176) | success | · |
| 2026-12-02 07:49:18 | `r166.yml` | [46835812334](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46835812334) | success | · |
| 2026-12-02 08:05:42 | `r167.yml` | [46838171076](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46838171076) | success | · |
| 2026-12-02 08:22:18 | `r168.yml` | [46840658247](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46840658247) | success | · |
| 2026-12-02 08:35:55 | `r169.yml` | [46842763356](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46842763356) | success | · |
| 2026-12-02 08:51:14 | `r170.yml` | [46845185100](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46845185100) | success | · |
| 2026-12-02 09:04:21 | `r171.yml` | [46847316254](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46847316254) | success | · |
| 2026-12-02 09:17:32 | `r172.yml` | [46849513230](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46849513230) | success | · |
| 2026-12-02 09:29:06 | `r173.yml` | [46851445415](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46851445415) | success | · |
| 2026-12-02 09:37:59 | `r174.yml` | [46852945833](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46852945833) | success | · |
| 2026-12-02 09:49:19 | `r175.yml` | [46854857138](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46854857138) | success | · |
| 2026-12-02 10:08:29 | `r176.yml` | [46858111911](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46858111911) | success | · |
| 2026-12-02 10:16:49 | `r177.yml` | [46859528350](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46859528350) | success | · |
| 2026-12-02 10:28:29 | `r178.yml` | [46861523824](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46861523824) | success | · |
| 2026-12-02 10:40:28 | `r179.yml` | [46863545577](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46863545577) | success | · |
| 2026-12-02 10:51:09 | `r180.yml` | [46865339257](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46865339257) | success | · |
| 2026-12-02 11:13:28 | `r181.yml` | [46869057065](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46869057065) | success | · |
| 2026-12-02 11:22:48 | `r182.yml` | [46870614298](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46870614298) | success | · |
| 2026-12-02 11:38:24 | `r183.yml` | [46873183862](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46873183862) | success | · |
| 2026-12-02 11:52:19 | `r184.yml` | [46875467028](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46875467028) | success | · |
| 2026-12-02 12:34:24 | `r185.yml` | [46882439664](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46882439664) | success | · |
| 2026-12-02 12:56:24 | `r186.yml` | [46886190753](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46886190753) | failure | · |
| 2026-12-02 13:10:31 | `r187.yml` | [46888677399](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46888677399) | success | · |
| 2026-12-02 13:29:06 | `r188.yml` | [46891957671](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46891957671) | success | · |
| 2026-12-02 13:37:46 | `r189.yml` | [46893529618](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46893529618) | success | · |
| 2026-12-02 13:56:37 | `r190.yml` | [46896960238](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46896960238) | success | · |
| 2026-12-02 14:17:09 | `r191.yml` | [46900815776](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46900815776) | success | · |
| 2026-12-02 14:38:51 | `r192.yml` | [46905023909](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46905023909) | success | · |
| 2026-12-02 14:54:08 | `r193.yml` | [46908042903](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46908042903) | success | · |
| 2026-12-02 15:04:45 | `r194.yml` | [46910183472](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46910183472) | success | · |
| 2026-12-02 15:21:51 | `r195.yml` | [46913651314](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46913651314) | success | · |
| 2026-12-02 15:37:28 | `r196.yml` | [46916861187](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46916861187) | success | · |
| 2026-12-02 15:54:57 | `r197.yml` | [46920414072](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46920414072) | success | · |
| 2026-12-02 16:05:54 | `r198.yml` | [46922319031](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46922319031) | success | · |
| 2026-12-02 16:12:44 | `r199.yml` | [46923364597](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46923364597) | success | · |
| 2026-12-02 16:38:21 | `r200.yml` | [46927443169](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46927443169) | success | · |
| 2026-12-02 16:51:34 | `r201.yml` | [46929295668](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46929295668) | success | · |
| 2026-12-02 21:13:57 | `n204.yml` | [46972074331](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46972074331) | success | · |
| 2026-12-02 21:17:57 | `n205.yml` | [46972809792](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46972809792) | success | · |
| 2026-12-02 21:30:47 | `n207.yml` | [46975122154](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46975122154) | success | · |
| 2026-12-02 21:37:50 | `n211.yml` | [46976388656](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/46976388656) | success | · |

</details>

<details>
<summary>Совместные перестройки и новые волны · декабрь (51)</summary>

| Старт (UTC) | Workflow | Запуск | Статус GitHub | Научное примечание |
|---|---|---|---|---|
| 2026-12-05 01:17:14 | `n217.yml` | [47460327260](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47460327260) | success | · |
| 2026-12-05 02:02:54 | `n218.yml` | [47465138390](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47465138390) | success | · |
| 2026-12-05 02:25:59 | `n219.yml` | [47467490319](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47467490319) | success | · |
| 2026-12-05 08:30:53 | `n220.yml` | [47499490585](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47499490585) | success | · |
| 2026-12-05 14:30:03 | `n221.yml` | [47530859363](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47530859363) | success | · |
| 2026-12-05 20:32:27 | `n222.yml` | [47566000345](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47566000345) | success | Две конкурирующие равные перестройки; сокращения нет |
| 2026-12-06 02:28:37 | `n223.yml` | [47598408431](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47598408431) | success | · |
| 2026-12-06 08:26:48 | `n224.yml` | [47627919528](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47627919528) | success | · |
| 2026-12-06 14:24:22 | `n225.yml` | [47660642795](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47660642795) | success | · |
| 2026-12-06 20:37:08 | `n226.yml` | [47698756492](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47698756492) | success | 19 равных опор; из 80 различных обходов 23 повторили 288 843 497 |
| 2026-12-06 23:51:51 | `n227.yml` | [47718723429](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47718723429) | success | · |
| 2026-12-07 00:13:11 | `n228.yml` | [47720920225](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47720920225) | success | · |
| 2026-12-07 00:28:44 | `n229.yml` | [47722653300](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47722653300) | success | · |
| 2026-12-07 00:43:09 | `n230.yml` | [47724258039](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47724258039) | success | · |
| 2026-12-07 03:33:31 | `n231.yml` | [47743198331](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47743198331) | failure | · |
| 2026-12-07 17:14:02 | `m232.yml` | [47876237320](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47876237320) | failure | · |
| 2026-12-08 01:02:21 | `r233.yml` | [47959092813](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47959092813) | success | Синтетическое сравнение настроек; не поиск нового маршрута |
| 2026-12-08 02:39:14 | `q234.yml` | [47972562972](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/47972562972) | success | · |
| 2026-12-08 06:31:42 | `q235.yml` | [48002962930](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48002962930) | failure | · |
| 2026-12-08 12:23:17 | `q236.yml` | [48059114533](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48059114533) | success | · |
| 2026-12-08 18:14:56 | `q237.yml` | [48127898054](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48127898054) | success | · |
| 2026-12-09 00:00:58 | `q238.yml` | [48192091172](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48192091172) | success | Совместная перестройка проходов; 49 разных равных полных туров, сокращения нет |
| 2026-12-09 05:42:29 | `q239.yml` | [48238057812](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48238057812) | success | · |
| 2026-12-09 11:26:37 | `q240.yml` | [48291413671](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48291413671) | success | · |
| 2026-12-09 17:09:58 | `q241.yml` | [48358217531](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48358217531) | failure | · |
| 2026-12-09 23:13:55 | `q242.yml` | [48428403301](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48428403301) | success | · |
| 2026-12-10 05:03:54 | `q243.yml` | [48476647767](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48476647767) | success | · |
| 2026-12-10 10:52:23 | `q244.yml` | [48529527440](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48529527440) | success | · |
| 2026-12-10 16:30:45 | `q245.yml` | [48593648127](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48593648127) | success | · |
| 2026-12-10 22:11:37 | `q246.yml` | [48659709589](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48659709589) | success | · |
| 2026-12-11 03:54:58 | `q247.yml` | [48709327140](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48709327140) | cancelled | · |
| 2026-12-11 04:02:03 | `q247-stop.yml` | [48710195649](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48710195649) | success | Остановка / аудит, не научный прогон |
| 2026-12-11 04:03:36 | `q247-audit.yml` | [48710382627](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48710382627) | success | Остановка / аудит, не научный прогон |
| 2026-12-11 04:14:48 | `q248.yml` | [48711768065](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48711768065) | success | · |
| 2026-12-11 09:58:00 | `q249.yml` | [48759093176](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48759093176) | success | · |
| 2026-12-11 15:45:46 | `q250.yml` | [48817235572](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48817235572) | success | · |
| 2026-12-11 21:37:48 | `q251.yml` | [48881128840](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48881128840) | success | · |
| 2026-12-12 06:19:48 | `q252.yml` | [48940945404](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48940945404) | success | · |
| 2026-12-12 13:27:57 | `q253.yml` | [48979810346](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/48979810346) | success | · |
| 2026-12-12 20:26:01 | `q254.yml` | [49022194600](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49022194600) | success | · |
| 2026-12-13 02:11:45 | `q255.yml` | [49055059742](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49055059742) | success | · |
| 2026-12-13 07:58:14 | `q256.yml` | [49084541476](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49084541476) | success | · |
| 2026-12-13 13:48:45 | `q257.yml` | [49117521332](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49117521332) | success | · |
| 2026-12-13 19:39:43 | `q258.yml` | [49154614477](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49154614477) | success | · |
| 2026-12-14 01:24:23 | `q258r.yml` | [49191485244](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49191485244) | success | · |
| 2026-12-14 01:29:57 | `q259.yml` | [49192084301](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49192084301) | failure | · |
| 2026-12-14 07:23:55 | `q260.yml` | [49234849581](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49234849581) | success | · |
| 2026-12-14 13:14:56 | `q261.yml` | [49294750127](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49294750127) | success | · |
| 2026-12-14 19:07:47 | `q262.yml` | [49368676070](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49368676070) | success | · |
| 2026-12-15 01:14:20 | `q263.yml` | [49436421057](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/49436421057) | success | 20 заданий; лучший пересчитанный результат равен прежнему |
| 2026-12-17 21:16:58 | `q264.yml` | [50159709232](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions/runs/50159709232) | success | Совместный A/B/C: 20 графов без сокращения; 37 с, 0 тайм-аутов |

</details>
