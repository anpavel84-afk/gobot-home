# GoBot Home — единый паспорт фактического состояния

## Смена темы после управления реле — 1 января 2027

Установлен a154fe27a6e656466585e582b57a27d73a61c108. Колонка ready,
capture_connected. Проверены резервные копии, сохранность политик, журналов
расходов и пользовательских данных. Чтение состояния Tuya успешно.

До установки после успешного переключения и правильного подтверждения
ассистент повторял отказ на другие вопросы без новых вызовов реле.
Подтверждение звучит вне истории Realtime, поэтому сервер теперь отправляет
удаление соответствующего входного аудиосообщения в текущем соединении
и исключает его повторную подачу из рабочей памяти. Локальный журнал
сохраняется. Добавлены правила смены темы и направления прямых команд
в инструмент. Причина отдельных ошибок провайдера по журналу не установлена.

46 проверок с имитацией сервисов прошли, включая управление, новый вопрос
и повторное управление в одном соединении. После установки живая проверка
смены темы на колонке ещё не проводилась.

## Озвучивание результата реле — 1 января 2027

Установлен 0ca7813b7ef478f173f012b88ad4d7e917a1cf9e, колонка ready,
capture_connected. До обновления сервер подтвердил оба направления
переключения, но один голосовой ответ противоречил подтверждённому состоянию.
Другие варианты распознавания не доходили до инструмента. Расширены
ограниченные варианты команды, для озвучки передаётся только серверный
текст вне истории диалога. В диагностике различаются запрос и подтверждение
реле. 55 проверок с имитацией реле прошли. Живая озвучка и физическое
переключение после этой установки требуют проверки.

## Голосовое управление реле — 1 января 2027

На PLAN установлен c3dde70846e559031aef8de63ee7b8e6167217f9.
Колонка ready, capture_connected. Для server VAD на устройстве добавлено
300 мс звука перед началом распознанной речи в пределах активного ввода.
По решению владельца короткая команда с усечённым глаголом и известным
названием реле означает включение без уточнения. При потере начала
команды выключения возможна ошибка направления. 49 проверок прошли
с имитацией реле. Физическое переключение после установки не проверено.

## Реле кондиционера на терминале Sophia — 1 января 2027

Установлен 416685afebe1e924ce6a74b78fb38fbb3615f159. После перезапуска
подтверждены ready и capture_connected, сохранность данных и настроек.
В журнале обнаружены искажение названия и отказ общего инструмента.
Дополнительно устранена зависимость управления привязанным реле от права
изменения общих настроек. Это право у терминала остаётся выключенным.
38 точечных тестов прошли, включая политику постоянного терминала с
имитацией реле и голосового провайдера. Реальное чтение Tuya прошло.
Переключение питания голосом после установки ещё не проверено.

## Кондиционер: локальный маршрут перед разговором — 1 января 2027

**Установлено:** runtime **f45ba5bba49aace85398092b057879297c4efb5a**,
колонка ready/capture_connected, 0 active turns. Guarded installer подтвердил
backup, сохранность existing encrypted relay credential, profiles/policies/
ledgers, relay/timer/archive rows и двух прежних WIP. Firmware не менялась.
Private installer: relay_route_update_20270101.py; текущий receipt и source-only
rollback находятся в HOST-INTEGRATOR-private/relay-server-update-current.json
и указанном checkpoint. Rollback baseline: 5ca254c, без восстановления живых DB.
Read-only provider проверен до установки (off). После установки реальная
голосовая команда/физическое питание ещё не приняты Owner; не выдавать fake relay
за аппаратную приёмку. Платных модельных проб и новых power commands=0.

Owner сообщил, что сохранил ключ через другой чат. Проверено: existing relay
admin configured=true, region=eu. Реальный signed read-only token/details вызов
подтвердил identity/status/switch_1, реле off; power commands этой проверки=0.
Runtime перед исправлением: 5ca254c, ready, 0 active turns/voice streams.

Обнаружен незавершённый WIP другого чата в realtime.py/skill_catalogue.py:
фоновой обработчик использовал result.answer вместо ToolResult.text,
вызывал response(instructions=...), несовместимый с Direct.response(), и содержал
повреждённые русские строки. Оригиналы сохранены приватно на PLAN. Его намерение
перенесено в Direct-session input path: локальная команда исполняется до обычного
ответа без зависимости от model tool selection. Используются прежние
mode_action_ack / response admission, а не новый голосовой тракт. Повторная ASR
доставка не запускает вторую операцию. Expert input завершает локальное действие
без CLI и сохраняет постоянный выбранный режим. Сохраняются turn/input/transport,
Stop/mute, owner/Family fences, durable relay claim/readback, существующие квоты.

Явные команды включи/выключи/отключи + разрешённое имя допускают запятую после
глагола и вариант «комдей». Неоднозначные «ключи коней» и отдельное предложение
«Россия. Включи…» не превращаются автоматически в power command. Отрицания,
цитаты и условия сохраняют запрет. Подтверждение: «Питание кондиционера включено /
выключено», без обещания температуры или физически подтверждённого HVAC.

**35 targeted tests PASS** за 4.91s, fake provider/relay и временная SQLite:
реальный native handler, automatic local input без function call, fast/expert,
on/off/отключи, replay, запреты/Stop, неизвестный исход и source readback.
Большой регресс и платные voice/CLI пробы не выполнялись. Новый кандидат на
момент записи ещё не установлен; после guarded установки требуется ручная
голосовая/физическая приёмка. Firmware и секреты не публикуются.

## Tuya relay: привязка подтверждена, серверный кандидат — 1 января 2027

**Установка после проверок:** runtime **6ea7c7c6ac5d13d156df4b43f45a1a23f85f53b2**
установлен idle-only поверх bd3ac455; колонка ready/capture_connected.
WAL-aware backups проверены, сохранены WIP, profiles, policies, ledgers,
timer/archive rows и actual working/archive policies. Firmware не менялась.
Private receipt/rollback: HOST-INTEGRATOR-private/relay-server-update-current.json
и checkpoint, указанный в нём. Откат source-only к bd3ac455 по сохранённому
ROLLBACK-SOURCE.txt с idle stop/start; live DB/ledger не восстанавливать поверх.
Read-only HTTP: relay page/script/status=200, no-store; configured=false.
Браузер на PLAN показал owner provisioning form. Последний шаг — разрешённое
сохранение existing project credential через эту форму и live read-only proof.
Ключ пока не считан и не сохранён; provider power/voice E2E всё ещё не выполнены.
Предыдущая формулировка «кандидат не установлен» ниже фиксирует этап до установки.

После переноса выбранного Owner реле в новое приложение и выбора **Central Europe**
штатная QR-авторизация завершилась: после Search подтверждены **1 app account /
1 linked device**, **Interruptor mini Módulo Paralelo 1CH 16A**, Online, category kg.
Device Debugging подтверждает Boolean **switch_1**. Идентификаторы, credentials,
адреса и account codes не публикуются. Старый EKAZA account имел Argentina;
Owner уточнил новый account region как Казахстан/Россия. Америка не должна
подставляться по физическому местонахождению PLAN. Это подтверждённая привязка
provider, **не** голосовое управление и не доказательство физической работы HVAC.

Реализован серверный кандидат smart_home_relay.py: только один разрешённый
switch_1, фиксированный allowlist Tuya endpoints, TLS, стандартная подписанная
авторизация, ограниченные ответы/таймауты, без retries. Windows DPAPI config
отделён от модели; identity платы разрешается сервером в existing owner admin.
relay_operations в существующей SQLite сохраняет claim ДО обращения к provider,
reconnect/replay/неопределённый исход не повторяют команду. Успех требует
provider state readback; это не акустическая/физическая приёмка кондиционера.

Native B gobot_tool сверяет просьбу с исходным транскриптом; callback проверяет
current turn, input/transport epoch, Stop/mute, owner device permission и Family
scope до side effect. Новый owner-only /sophia/settings/relay/ использует прежнюю
admin boundary; configure сначала выполняет только read-only identity/state
проверку и затем сохраняет ключ зашифрованно, без power commands.
Без конфигурации сохраняется честный unavailable. A/C не объявляются принятыми
для нового управления; интеграция expert-local relay остаётся отдельной проверкой.

Проверки: **259 tests + 118 subtests PASS** (relay transport/service, старые
named aliases/catalogue/behavior guards), **81 PASS** (admin/security/panel,
Realtime WS и Live native), **5 PASS** реального native handler с fake relay:
две равнозначные команды, replay, выдуманный аргумент модели, отрицание и запрет
owner guard. Полный pytest был запущен и остановлен после начальной части;
полным регрессионным PASS это не считается. Все пробы бесплатные, без устройств.
Последний read-only runtime: bd3ac45541b7e8d7e06fc0250a386195a8cf3567, ready,
0 active turns/voice streams. Кандидат на момент этой записи не установлен,
ключ Tuya не считан/не сохранён, реальных power commands=0, firmware без изменений.

## EKAZA: QR не завершает привязку — 1 января 2027

Owner повторно сканировал QR штатным приложением EKAZA и сообщил об исчезновении
кода без подключения. Проверка существующего cloud project после закрытия QR
и Search: **0 app accounts / 0 linked devices**, Eastern America Data Center.
Это не успешная авторизация управления. Новый QR без диагностики не предлагается.

В Service API после полной загрузки подтверждены **6 authorized services**, включая
IoT Core, Authorization Token Management и Smart Home Basic Service. Первоначальный
ноль во время загрузки не был окончательным состоянием; новые разрешения не выдавались.
OEM OAuth H5 не настроен: список Apps for Login Authorization пуст. Это отдельный
механизм, не готовая форма входа EKAZA.

Ранее выбранный Western America заменён на Eastern America с email-подтверждением
приостановки старого региона; provider сообщает сохранение данных при suspension.
Eastern выбран по стандартному соответствию Brazil, **но реальная страна аккаунта
EKAZA и OEM mapping ещё не подтверждены**. Точное объяснение провала QR пока не
установлено; несовместимость EKAZA нельзя объявлять доказанной. Следующий шаг —
проверить Region именно app account, затем согласовать правильный способ привязки.
Не требуется сброс реле, удаление устройств из Alexa или повторное сопряжение
без отдельного обоснования. Local key целевого реле не получен; реальных power
commands=0. Сервер/прошивка/квоты не менялись, прежние WIP сохранены.

Официальные условия привязки и соответствия региона:
https://developer.tuya.com/en/docs/iot/link-devices?id=Ka471nu1sfmkl
и https://developer.tuya.com/en/docs/iot/oem-app-data-center-distributed?id=Kafi0ku9l07qb.

## «Кондей/кондиционер» и LAN Tuya — 31 декабря 2026, уточнение

Основное имя исправлено на **Кондиционер**, target capability
smart_home.ekaza_air_conditioner. «Кондей», «кондиционер», «кондёр/кондер»,
«кондик», «кандей», «конде», «конди» и прежние ASR-варианты Канди/Кэнди/Candy
разрешаются в одну цель при строгой команде включи/выключи/включить/выключить.
Никакого fuzzy переключения неизвестных имён или расширения ACL.
**238 tests + 118 subtests PASS**, негативные/цитатные/compound guards сохранены.
Source-only: runtime с этими aliases не обновлялся, реального control handler
пока нет, ответ остаётся конкретным «доступ к EKAZA не настроен».

По просьбе Owner проверен IP-путь: bounded TCP-connect 6668 по текущему /24
нашёл два endpoint; passive UDP 6667 дал Tuya advertisement. Повтор через
TinyTuya **1.22.1** установил два Tuya responder с protocol **3.4 и 3.5**,
device IDs доступны. Использован только discovery с poll=False,
forcescan=False, poll_configured=False; без status/power/credential negotiation,
key guessing, cloud login или provider calls. Библиотека установлена с --no-deps
в отдельный HOST-INTEGRATOR-private/tuya-discovery-20261231/vendor;
production venv/dependencies не менялись. Идентификаторы и IP только в
приватном candidates-private.json, не в Git. Прежний passive тест с привязкой
к unicast адресу был неполным: wildcard UDP listener + фильтр source subnet
получает broadcast; более раннее отсутствие ответов не доказывало отсутствие Tuya.

Это подтверждает наличие LAN Tuya endpoints, **не** identity выбранного EKAZA
«Кондея» и **не** работающий on/off. Требуется сопоставление device ID/IP из
сведений EKAZA и штатный authorised local key для выбранного устройства.
Без ключа 3.4/3.5 управление не проверяется. Реальных power commands=0,
cloud calls=0, firmware/runtime/квоты не менялись, прежние WIP сохранены.
Официальный library setup/control contract: https://github.com/jasonacox/tinytuya.



## Команды имени «Канди» — 31 декабря 2026, source-only

Owner запросил «включить Candy / выключить Candy» для выбранного EKAZA relay
«Кондей». В existing QuickIntent/skill-readiness добавлены строгие alias
Канди/Кэнди/Candy/Кондей с explicit desired_state on/off. Это имя цели, не
новый прибор, ACL или capability grant; Tomada не включена. Отрицания, цитаты,
условия, compound/отложенные команды к этой цели не привязываются.

Adapter/control access пока **не настроены**. Путь возвращает конкретно
«Канди ещё не подключён… нужен доступ к EKAZA… команда не отправлена»,
abstained=true/verified=false. Нельзя выдавать это за рабочий on/off или
физическое изменение реле. Нужны точные device info/authorised access для
выбранного модуля; generic Wi-Fi/Alexa membership этого доступа не дают.
**210 tests + 118 subtests PASS** (named binding, catalogue, behavior library).
Это source-only checkpoint: runtime не развёртывался, firmware не менялась,
реальных power/API/CLI/model calls=0, два прежних WIP сохранены.

После включения лампы Owner повторная LAN discovery нашла третий miio responder
(новый кандидат коррелирует с подачей питания, identity не подтверждена).
Yeelight advertisement/открытый 55443 не появились. Это устраняет исходное
предположение о непременно неисправной Alexa-связи: на том screenshot лампа
была физически выключена, как уточнил Owner. Доступ к Xiaomi control ещё нужен.



## Уточнение smart-home scope по фото Owner — 31 декабря 2026

Owner явно выбрал **EKAZA «Кондей»**, карточка «Interruptor mini Módulo
Paralelo 1CH…» в приложении EKAZA. **EKAZA Tomada исключена**; её Offline
не является блокером выбранного «Кондея». На фото выбранный relay On.
Точный SKU не виден, температура/HVAC protocol из relay-карточки не следуют.
Первичный scope — адресное on/off relay, не произвольные климатические функции.

Второе устройство по Alexa screenshot — **Mi Smart LED Bulb Essential
(White and Color)**, brightness/color controls. Alexa показывает Device is
unresponsive: это не доказательство отключённого питания или отсутствия
лампы в локальной сети. Есть несколько региональных аппаратных вариантов
этой серии; MJDPL01YL/MJDPL04YL не назначаются по одному display name.
Необходимо проверить доступность в исходном Xiaomi Home и авторизованный
путь доступа. Два найденных ранее miio responder пока не сопоставлены с лампой.

Scope исправлен до выполнения действий. Никаких power/pairing/account/API calls,
новых credentials, изменений firmware/runtime или фиктивного control success.
Следующий необходимый ввод: видна ли лампа и управляется ли в Xiaomi Home,
затем точный регион/model/control access по официальной процедуре.
[Официальная Xiaomi инструкция](https://www.mi.com/ru/support/user-guide-pdf/mi-smart-led-bulb-essential-%28white-and-color%29/).
Прежний заголовок «лампа и розетка» ниже — первоначальная трактовка, заменена
этим уточнением Owner.



## Начато подключение лампы и розетки — 31 декабря 2026

Owner запросил управление существующими Xiaomi bulb и smart plug неизвестной
модели (возможно EKAZA), уже связанными с Alexa. Аудит: smart_home распознаётся
behavior/skill catalogue, но реальный исполнитель/контроллер не подключён.
Не включались capability flags и фиктивные устройства.

Выполнена ограниченная read-only LAN discovery: два miio responder, ни одного
Yeelight advertisement. Целевые известные LAN IP не открывают Yeelight 55443,
Tuya 6668 или Home Assistant 8123. За 8s passive listener не получил Tuya
advertisements; это не доказывает отсутствие Tuya-устройства. SSDP обнаруживает
router/TV, не идентифицирует искомую лампу/розетку. Точные модели miio responder
не подтверждены; token bytes не читались/не сохранялись. Power commands=0,
pairing/cloud calls=0, существующая Alexa-конфигурация не менялась.

Добавлен `tools/smart_home_discover.py`: explicit private IPv4 /24-or-smaller,
6s bounded discovery/128 packets per protocol, только официальные discovery
пакеты miio/Yeelight. Входящие URL не открываются, токены не выводятся,
обнаружение не означает enrollment/control. **9 бесплатных тестов PASS**;
реальный повтор tool подтверждает два responder. Server/firmware не менялись,
бюджеты/два прежних WIP сохранены. Подключение блокируется отсутствием точной
модели и authorised control path: нужны названия приложений и карточки
«Подключено через»/модель в Alexa для обоих устройств. Никакие аккаунты не
извлекались из Alexa, не использовались cookies/неофициальный remote API.

Официальные опоры: [Yeelight LAN protocol](https://www.yeelight.com/en_US/developer),
[Xiaomi Home integration](https://www.home-assistant.io/integrations/xiaomi_miio/),
[Tuya prerequisites](https://www.home-assistant.io/integrations/tuya/).
Home Assistant или новый платный cloud пока не устанавливались: выбор пути
после идентификации устройств, без слома существующей Alexa-привязки.



## Повторная жалоба на standby/голос — 29 декабря 2026, диагностика

Фактический HEAD 2a2a3e8; прежние два WIP сохранены. Автозапуск существует:
Startup/GoBot Sophia.lnk → project pythonw → sophia_terminal_startup.py
start --execute, правильный cwd. Windows LastBootUpTime — 14 декабря;
core supervisor тот же, все шесть сервисов running. Runtime bd3ac45541b7e8d7e06fc0250a386195a8cf3567.
В этот раз нет подтверждения отсутствующего автозапуска или остановленного
шлюза. Старые ошибки в append-only log не трактуются как новые.

Свежий gateway status (возраст <3s): active/cloud_ready/protocol_confirmed=true;
physical capture_connected/attached=true. Standby supported/rendered=true,
weather_available=true, source_status=received, error=null. Это протокольный
native render ACK, не визуальная проверка экрана человеком. Противоречие с
сообщением Owner «Я рядом» остаётся неразрешённым; откат firmware не доказан.
USB serial ports на PLAN отсутствуют, текущая версия платы по UART не проверена;
последняя установленная/проверенная версия в предыдущем receipt — v424.

В opted-in DPAPI-журнале только текущей board session проверена последняя
попытка: uplink есть, provider VAD start/end (~1.216s), ASR completed, но
0 символов; gate завершил ход input_transcription_failed_or_empty.
Это не сетевой startup bind failure и не подтверждение исправного акустического
микрофона. Причина пустого ASR не установлена. Raw audio не записывался,
домашние транскрипты не публикуются. Сервисы не перезапускались, прошивка/
конфигурация/квоты не менялись; automatic paid calls=0. Нужна текущая
физическая проверка экрана/повторной пользовательской фразы; при сохраняющемся
несоответствии — USB для точной версии/локальной диагностики.



## Восстановлен шлюз после ошибки автозапуска — 22 декабря 2026

При обращении Owner stack partial: core Brain/Bridge/voice/images running,
Gateway/browser stopped. Последний gateway startup log (14 декабря) содержит
`OSError: could not bind ... 192.168.3.15:18789`; launcher остановился с
`new_external_process_identity_lost`, до запуска browser. Это отдельный сбой,
не повтор WinError 5 supervisor. Журнал подтверждает недоступность bind-адреса
в момент запуска; причина/точный момент готовности Wi-Fi тогда не измерены.
22 декабря адрес Preferred, порт свободен. Статус gateway на диске был старым
и не трактовался как текущая живая сессия.

Проверены process ownership, отсутствие active turns/voice streams/inputs;
сохранена приватная копия конфигурации и receipt. Запущены только отсутствующие
Gateway/browser; Brain/supervisor/firmware не перезапускались. Все шесть
сервисов running, runtime **bd3ac45541b7e8d7e06fc0250a386195a8cf3567**.
Физический transport attached/capture_connected=true; standby
supported/rendered/weather_available=true, source_status=received, error=null.
Новых automatic paid calls=0, конфигурация/бюджеты не изменялись.

В существующий one-shot launcher добавлена bounded готовность configured IPv4:
локальный bind на ephemeral port, без подключения к модели и без открытия
слушающего сервиса. До старта workers ждёт до 240×250ms; затем конкретный
`configured_gateway_address_not_ready`, без частично запущенного core.
После ожидания повторно проверяются process state/approved commands.
Это ожидание сети перед единственным запуском, не paid retry/watchdog и не
смена адреса на 0.0.0.0. **31 бесплатный тест PASS** (startup/adoption/supervisor),
включая DHCP delay и отсутствие workers/изменения существующих данных при
network timeout. Изменение launcher действует из рабочего checkout при
следующем logon; полный reboot PLAN и голосовая ручная проба не выполнены.
Прежние два чужих WIP сохранены. Master не менялся.



## Standby recovery и локальный fallback — 9 декабря 2026

Серверный runtime **b6de432b9514c0433865e3f360144e13054dc85f** восстановлен:
Brain/Bridge/voice/images запущены штатным supervisor. Gateway/browser при
серверном восстановлении не перезапускались. Получен настоящий standby render
ACK: supported/rendered/weather_available=true, source_status=received,
error=null. Сбой WinError 5 публикации process manifest исправлен в b6de432;
29 бесплатных Windows-тестов, включая удерживаемый deny-delete handle, PASS.
WAL-aware backup проверен; профили, политики, ledgers, строки архива/таймеров
и прежний WIP сохранены. Paid model probes=0, quota/policy writes=0.

Установлен firmware **0.4.24-dev-standby-safe-v1**, app SHA256
`7e79eea64f5cf02ecc8bd5c592b47727ca9b780ef937bc2d92b425ee910a4efc`,
3719888 bytes. Пейзаж — локальная idle-сцена, а не право, выдаваемое host
snapshot. До синхронизации и после 48h без подтверждения часов показывается
`--:--` и «Нет связи»; старая погода скрывается после прежних 30min.
Listening/Thinking/Speaking, mute, notices и таймеры сохраняют приоритет.
Изменены ровно четыре файла кандидата: версия CMake/build_info, один predicate
idle-отрисовки application.cc, bounded StandbyUi. Все прочие main sources,
audio/wake/touch/image transport, SDK config и встроенные модели сохранены.

Offline build в pinned IDF6.0.1/network=none: PASS. Native C++ ASan/UBSan
state test и настоящий 240×240 renderer для unknown/fresh/expired/listening:
PASS; unknown preview просмотрен. Это desktop-renderer, не фото LCD.
37 бесплатных Python tests PASS (supervisor/startup/adoption + v423/v424
manifest/install guards); esptool checksum/validation hash: valid, ESP32-S3.
Guarded USB install выполнен: проверены enrolled identity, security и три
factory backup; точный v423 подтверждён до записи, app-only v424 проверен
после неё. UART: версия v424, Wi-Fi/enrolled=1, muted=0, phase/upload=0.
NVS/assets не записывались, partition/OTA metadata побайтно неизменны.
Gateway перезапущен один раз только для USB обслуживания; browser и Brain
при прошивке не перезапускались. После подключения **ready=true**, настоящий
standby renderer ACK **supported/rendered/weather_available=true**, error=null.
Профили, политики, ledgers, архив/таймеры и прежний WIP сохранены. Ручная
акустическая/LCD-приёмка после v424 не выполнена; до обновления Owner 5 декабря
подтвердил разговор и реальные картинки собаки/носа. Новых paid probes=0.

[Content-free evidence](evidence/sophia-standby-persistent-20261209.json).
Код firmware/checks: **1184482cb186510a5dbbed6ccce38e22c8198c31**;
Brain runtime отдельно **b6de432b9514c0433865e3f360144e13054dc85f**.
App-only rollback на exact v423 через `tools/sophia_standby_safe_app_install.py`
с current/target pair в обратном порядке; только при idle, owned-Gateway
maintenance, проверке идентичности платы, security/backups и owner Mute.
Образ v423: приватный `HOST-INTEGRATOR-private/sophia-images-v423-b42116e8112d.bin`.
Полный guarded forward receipt и исходный app сохранены в приватном
`standby-v424-usb-install-20261209`. Исходники server rollback — ace3bb2,
без отката живых БД/расходов, по `ROLLBACK-SOURCE.txt` серверного checkpoint.
Master не менялся. Старые разделы ниже — история, не текущее состояние.



## Повторное исчезновение standby — 9 декабря 2026, диагностика

Рабочий HEAD 94d0fdf, прежний WIP сохранён. Фактический stack **partial**:
Gateway/browser работают, Brain/Bridge/voice/images остановлены. Supervisor
завершился с **PermissionError / WinError 5** при `processes.tmp.replace` →
`processes.json`; его finally остановил всех четырёх работников. Это другая
причина, чем исправленный detached_expired tombstone. На входе Gateway нет
cloud_ready, поэтому нет standby snapshots и разговора.

Исправление существующего supervisor: process manifest публикуется только при
смене identities (это не heartbeat), Windows sharing/access locks получают
шесть коротких попыток, затем публикация откладывается до следующего tick.
Последний атомарный manifest остаётся целым, живые workers не завершаются из-за
этой блокировки; defer/recover логируются без flooding. При исчезновении файла
он создаётся заново. Другие классы ошибок не маскируются как sharing lock.
**29 бесплатных тестов PASS**, включая настоящий Windows deny-delete handle,
неизменность последнего manifest и успешную запись после освобождения handle.
Никакие worker/API quotas не увеличены. Установка/готовность записываются ниже.

## Установлено восстановление истёкшего transport — 5 декабря 2026

Runtime **ace3bb2a9a90b37ff87463923ffd0fff970f248c**, firmware по UART
**0.4.23-dev-sophia-images-v1**; прошивка не менялась. До обслуживания Gateway
повторял `logical_conversation_closed`, физических Brain-сессий было 0.
В журнале: receive timeout → detach → через час `detached_expired`. Исходная
причина сетевого timeout не установлена; сам timeout не доказывает дефект Wi-Fi.
Последующая блокировка объяснена стабильным ID, указывающим на used tombstone.
Без host snapshots firmware по истечении 48 часов скрывает неподтверждённые
часы, поэтому исчезнувший standby не означал откат установленного v423.

После WAL-aware backup и серверной установки: **ready=true,
capture_connected=true, generation_allowed=true**, standby **supported/rendered /
weather_available=true, source_status=received, error=null**. Настоящий native
renderer ACK получен; человеческий голосовой вопрос после обслуживания ещё
не проверялся. Профили, политики, ledgers, таймеры, постоянный архив и два WIP
сохранены. B pending_hangups=0 / unknown response usage=0 до и после;
исторические 16 starts / 76 response attempts / 76 usage rows не обнулялись.
C quarantine/reserve не менялись, финансовое разрешение не расширялось.
Автоматических платных модельных проб **0**, настройка квот не менялась.

Durable fix: полностью закрытый used device transport с `detached_expired`
получает successor с новым ID и прежним разрешённым conversation scope, проходя
все исходные fresh admission/pending-cost проверки. Закрытый экземпляр и его
операции сохраняются. Явный close, closing, чужая identity и unknown usage не
превращаются в разрешение. Проверено **110 бесплатными тестами**, включая
запрет повторного PCM/response/CLI и существующие explicit-close tests.

[Content-free evidence](evidence/sophia-expired-transport-recovery-20261205.json).
Rollback — source-only к 86c973b по `ROLLBACK-SOURCE.txt` нового
`HOST-INTEGRATOR-private/expired-session-server-update-*` checkpoint, с idle и
owned-process guards; живые БД/расходы не откатывать. Master не менялся.

## Standby/voice outage — диагностика 5 декабря 2026

До исправления: runtime 86c973b, весь stack running, но активных физических
Brain-сессий нет. Gateway отвергается с `logical_conversation_closed`.
Opted-in журнал содержит transport detach после receive timeout, затем close
с reason `detached_expired` через час. Использованная логическая сессия осталась
правильно закрытой, а постоянный ID шлюза каждый раз попадал в этот tombstone.
UART **0.4.23-dev-sophia-images-v1**, Wi-Fi/enrolled=1, muted=0, phase=0,
upload=0: это не подтверждение отката прошивки. Clock/weather перестали получать
snapshots; через 48 часов неподтверждённый clock скрывается штатным firmware
fallback. Поэтому старое лицо связано с отсутствием Brain, а не потерей v423.

Подготовлен серверный successor для только device + полностью закрытого
`detached_expired` использованного transport. Старый tombstone остаётся; новый
экземпляр получает иной session ID, тот же разрешённый conversation scope и
полные исходные admission/ACL/budget/pending-cost проверки. Gateway со старым
стабильным ID разрешается в этот successor; явный close, closing, неизвестная
причина и неизвестный расход не обходятся. Никакие пользовательские действия
или платные реплики автоматически не воспроизводятся. Восстановление логируется
как logical_session_recovered, не provider ACK. **110 бесплатных тестов PASS**,
включая исходные explicit-close guards и отрицательную проверку pending usage.
Установка и окончательная готовность фиксируются следующим checkpoint.

## Fox visual recovery установлено — 30 ноября 2026

Runtime **86c973bc9a6a671fbc2a2dcb9d4172bcb53c2537**, прошивка **v423 без
изменений**. После WAL-aware backup установлен серверный fix; профили,
политики, ledgers, таймеры, архив и прежний WIP сохранены. Обычный Gateway
восстановлен, колонка ready, ручной голосовой допуск доступен, часы/погода
подтверждены native ACK. Платных вызовов/новых квот/генераций/CLI не было.

Фактический журнал показал найденный asset и начало loading, но не sent /
decoded / rendered для этого результата. Механизм удаления frame при native
Ready внутри одного вопроса воспроизведён отдельно; исходный сырой native
transition в журнале не сохранялся. Теперь такой промежуток приостанавливает
доставку, сохраняет frame того же turn и возобновляет его только под новым
допустимым native context. Новый wake/touch, followup/new turn и Stop по-прежнему
удаляют старую картинку. «Хочу посмотреть на…» поддержано как explicit public
image intent, без новых прав генерации. Новые записи сохраняют visual_request
и конкретный explicit-intent rejection / paused reason вместо `other`.

**181 бесплатный тест PASS**. Бесплатный **аппаратный replay PASS**:
загрузка намеренно задержана → Ready → frame сохранён → Thinking/Speaking →
реальные JPEG decode/render ACK → фотография лисы из действующего локального
кэша Wikimedia Commons во время локального сигнала → Ready/очистка. Размеры
4,312 / 12,507 bytes, decode 45,467 / 59,596 µs (два наблюдения, не p95).
Это реальная плата/декодер/renderer с локальным тестовым звуком, не платная
модельная беседа и не человеческая визуальная приёмка нового голосового запроса.

[Content-free evidence](evidence/sophia-fox-visual-recovery-20261130.json).
Оригинальные разговоры остаются в opted-in DPAPI journal; расшифровки и
изображения в Git не добавлялись. Откат — server source-only к 0b5b81e по
ROLLBACK-SOURCE.txt нового WAL-aware checkpoint, с idle/owned-process guards;
живые пользовательские БД и финансовые журналы не восстанавливать из backup.

## Fox image incident — исправление подготовлено, 30 ноября

Разобран фактический opted-in журнал последней серии просьб о фотографии.
После уточнения сервер выдал image_card с одним найденным asset; Gateway
начал loading, но до sent/decoded/rendered не дошёл. Между голосовыми
ответами на один вопрос native Ready менял display context; Gateway ошибочно
приравнивал это к новой пользовательской задаче и удалял найденный frame.
Дополнительно offline replay показал, что естественное «хочу посмотреть на…»
не считалось explicit visual intent, хотя Composer мог подобрать фото.
Точная причина прежних tool errors в журнале была потеряна как `other`;
не восстанавливается задним числом.

Исправлены удержание frame внутри того же вопроса и повторная локальная
доставка при следующем принимающем native context. Настоящий wake/touch,
followup, новый turn, Stop/mute и transport end продолжают удалять старую
картинку. Это повтор чтения локального asset, не повтор платной генерации.
Добавлены explicit intent для естественного желания увидеть публичное
изображение, с сохранением отрицаний и прежних source/generation gates;
точные visual tool/pause diagnostics. Бесплатный targeted gate **181 PASS**.
Прошивка v423 не меняется. Следующая запись фиксирует фактическую установку
и бесплатный аппаратный replay паузы, без публикации транскриптов.

## Установлены изображения ответа на LCD — v423, 30 ноября 2026

Физическая Spotpear: **0.4.23-dev-sophia-images-v1**, SHA256
**b42116e8112d58f204b208220be41785d14a351102e766c0a50878c414ae6d49**,
3,719,824 bytes. Подтверждены app-only write/ROM verify, новая версия в UART,
Wi-Fi/enrolled=1, muted=0, phase=0, upload=0. Partition/OTA совпали; NVS,
assets, enrollment и второй слот не записывались. Factory backups и точный
обратный переход к v422 проверены перед установкой.

Серверный runtime: **0b5b81e4425092eee0bd78a90ceda9e5a9e84330**.
Обычный Gateway восстановлен, колонка ready/capture_connected, действующий
ручной голосовой допуск доступен. Возвращены реальные standby ACK и свежая
домашняя погода; админка отвечает 200. Политики, профили, расходы, таймеры,
постоянный архив и прежние два WIP-файла сохранены после обоих обслуживаний.

Бесплатная аппаратная проверка **PASS**: настоящий SophiaConnection доставил
синтетический JPEG, затем существующую фотографию из публичного источника в
локальном кэше. ESP выполнила настоящий JPEG decode и native framebuffer render,
вернула оба ACK во время локального трёхсекундного PCM/Opus сигнала. Подтверждены
started/finished receipts воспроизведения, продолжение capture и локальное
очищение изображения при Ready. JPEG 4,312 / 11,063 bytes, decode **45,410 /
58,557 µs** — только два наблюдения, не p95 и не обещание общей задержки.
Это физический транспорт/декодер/renderer, **не человеческая визуальная или
акустическая приёмка и не реальный CLI/модельный разговор**. Платных API,
CLI-задач и генераций в проверке **0**, автоматических повторов не было.

Для обычных и экспертных ответов теперь подключён тот же существующий
двухстадийный Visual Composer. Найденная картинка заменяет лицо после decode;
новый вопрос, Stop, mute и смена транспорта отсеивают старые картинки. При
неудаче остаётся лицо/подходящий Stage 1, без сообщения «изображение недоступно».
Платная генерация остаётся под существующими policy/consent/квотами; они не
расширялись. Голосовой поток не ждёт загрузки изображения.

Проверки: **1964 PASS / 2 SKIP** в compatibility gate (93 файла), затем
**22 PASS** для окончательных manifest/hash pins и телеметрии/receipt guards;
native state и actual handler ASan/UBSan. Первый compile отклонил неверный тип
старого C-string helper — исправлено; дополнительно проверены JPEG header bounds
и reset ревизии при reconnect. Неудачные кандидаты не устанавливались.
Диагностика после восстановления включена, dropped_events=0, error=null;
JPEG/сырой звук не пишутся в журнал.

Доказательства: [installation + hardware fixture](evidence/sophia-native-images-install-20261130.json),
[build](evidence/sophia-images-build-20261130.json),
[контракт и rollback](../firmware/spotpear/host/SOPHIA_IMAGES_V423.md).
Точный rollback: `tools/sophia_images_app_install.py`, обратная пара v423→v422
(262a3137…), files-only перед execute, после idle/identity/security/backup/Mute
guards и остановки только owned Gateway. Частная инструкция:
`HOST-INTEGRATOR-private/images-v423-ROLLBACK.md`; отдельный server source rollback
к 5221103 сохранён в WAL-aware backup. Живые БД/ledgers не откатывать.
Осталась ручная приёмка реального вопроса и экспертного ответа с картинкой на
LCD; автоматически платную беседу исполнитель не запускал. Master не менялся.

## Answer images v423 — подготовка 30 ноября 2026

В текущем Brain уже работал двухстадийный поиск и уточнение по экспертным
предложениям, но Gateway честно сообщал `device_visual_protocol_missing`:
native LCD не принимал JPEG. Добавлены отдельная ограниченная доставка из
существующего локального кэша, native JPEG decoder/render ACK, защита нового
вопроса/Stop/профиля/переподключения и приоритетов таймера. При сбое остаётся
лицо или уже подходящий Stage 1, без экранной ошибки изображения.

Собран и проверен **0.4.23-dev-sophia-images-v1**, SHA256
**b42116e8112d58f204b208220be41785d14a351102e766c0a50878c414ae6d49**,
3,719,824 bytes. Native state/actual handler ASan/UBSan прошли; 1719 остальных
main-файлов, SDK и Sophia model сохранены. Платные вызовы не выполнялись,
generation policy/consent/квоты не менялись. Кандидат ещё не установлен на момент
этой подготовительной записи; следующий checkpoint фиксирует установку и
реальную бесплатную аппаратную проверку, отдельно от человеческого разговора.
Контракт: [SOPHIA_IMAGES_V423](../firmware/spotpear/host/SOPHIA_IMAGES_V423.md).
Бесплатный совместимый gate: **1964 PASS / 2 SKIP**, 93 файла, 573.86 s;
последующие focused проверки окончательных pins/телеметрии: **22 PASS**.
Более ранний gate обнаружил один устаревший тест наблюдаемости: прежний
unsupported diagnostic для v422 восстановлен, проверки не отключались.

## Установлен native standby v422 — 29 ноября 2026

На физической Spotpear установлена **0.4.22-dev-sophia-standby-v4**,
SHA256 **262a3137094fc7c9af4eacd6e0bfb616639522ff08a9944eb28d6a1f7e069644**.
Подтверждены запись/ROM verify, UART новой версии, Wi-Fi/enrolled=1,
muted=0, phase=0, upload=0. App-only установка 0x20000 сохранила partition/OTA;
NVS, enrollment, assets и резервный слот не читались/не записывались.
Три factory backups и точный v421 rollback проверены до записи.

Сервер фактически загружен с **5221103a2ba230abdb2e61545228a65afd9f6c41**.
Brain/Gateway и админка доступны; колонка ready. Получены настоящие
standby_display capability и native renderer ACK: **supported=true,
rendered=true, weather_available=true, source_status=received, error=null**.
Это программное подтверждение кадра, не фотография LCD. Новое ожидание —
локальный пейзаж, часы/дата и текущая домашняя погода; активация использует
прежнее лицо. Человеческая проверка вида LCD, wake→лицо и разговора после
установки ещё не выполнена. WakeNet/аудио/touch/Stop/Mute не менялись.

Финальный бесплатный Windows gate: **1990 PASS, 2 SKIP** (86 файлов),
дополнительная проверка окончательных manifest/hash pins: **30 PASS**.
Native state/control/renderer ASan/UBSan и сборка offline прошли.
После WAL-aware backups и рестарта совпали профили, политики, финансовые
журналы, таймеры и постоянный архив. Диагностика включена, dropped_events=0,
error=null. Автоматических платных модельных вызовов **0**, квоты не менялись.
Во время server stop наблюдалось переходное несовпадение process manifest;
повторный read-only status подтвердил полную остановку, затем выполнен один
обычный start. Защита процесса не отключалась, write прошивки был один.

Доказательства: [installation receipt](evidence/sophia-native-standby-install-20261129.json),
[build provenance](evidence/sophia-standby-build-20261129.json),
[native contract/install/rollback](../firmware/spotpear/host/SOPHIA_STANDBY_V422.md).
Точный app rollback: тот же `tools/sophia_standby_app_install.py`, обратная
пара v422→v421 (2e0898e7…), текущая версия v422, сначала files-only, затем
один execute после idle/identity/backup/Mute guards и остановки owned Gateway.
Частная инструкция PLAN: `HOST-INTEGRATOR-private/standby-v422-ROLLBACK.md`;
source-only server rollback сохранён рядом с WAL-aware backup, без отката БД.
Expert answer images на LCD всё ещё не реализованы: это отдельная задача,
не следует считать пейзаж decoder/render delivery изображений ответа.
Master и два прежних WIP-файла не изменялись.

## Owner разрешил установку standby v422 — подготовка 29 ноября

Прямое разрешение «давай перепрошивай колонку, мне нравится» отменяет прежний
no-flash для этого кандидата. Финансовые допуски не расширяются. Найден и
проверен существующий SSH-профиль **agent-agency-vps**: hostname=vmi3510488,
исходный GoBot builder присутствует. SSH-ключи и сеть не менялись, лимит
Desktop Commander не обходился через его внутренний API.

По USB подтверждена текущая **0.4.21**, Wi-Fi/enrolled=1, muted=0, phase=0.
Три исходных factory backups и rollback v421 сверены по SHA256. На отдельной
копии точного v421 собран **0.4.22-dev-sophia-standby-v4**, SHA256
**262a3137094fc7c9af4eacd6e0bfb616639522ff08a9944eb28d6a1f7e069644**,
3,715,040 bytes, запас app slot 413,728 bytes. ESP32-S3 descriptor и полный
esptool checksum/hash валидны. Пин ESP-IDF сохранён (в образе v6.0.1), SDK,
аудио, WakeNet, touch/Stop/Mute и защищённые assets не изменены. Native C++
clock/state/контроль/ACK и реальный renderer прошли ASan/UBSan. Гладкие крупные
цифры — отдельный локальный atlas из существующего Noto Sans/OFL.

Добавлена отдельная типизированная доставка времени/текущей домашней погоды:
clock snapshot максимум раз в минуту, источник максимум раз в 15 минут,
weather TTL 30 минут, смена профиля и detach отсекают старые данные. Это
существующий Brain/WeatherClient, без новых платных моделей или voice calls.
Старый firmware без standby_display=1 не получает новых команд/запросов погоды.
Встроенная готовность кадра подтверждается настоящим renderer ACK; физическая
видимость ещё требует отдельного наблюдения. Картинки экспертных ответов этим
обновлением не реализуются.

Первый полный Windows gate выявил четыре отказа старого локального fixture:
он не принимал новые типизированные standby capabilities и метрики сигнала.
Fixture дополнен строгой проверкой этих метаданных, а не отключением проверок
обрыва/платных действий; targeted **113 PASS**. Финальный Windows gate:
**1990 PASS, 2 SKIP**, 86 файлов, 467.56 секунды. Образ пока **не установлен**, последующий checkpoint фиксирует
фактические runtime, app write, UART, ACK, сохранность данных и ограничение
физической приёмки.

[Контракт кандидата](../firmware/spotpear/host/SOPHIA_STANDBY_V422.md),
[build evidence](evidence/sophia-standby-build-20261129.json),
[реальный native raster, демонстрационные значения](evidence/sophia-native-standby-candidate-20261129.png).

## Экран ожидания и картинки: браузерный кандидат, 29 ноября

Проверенный действующий runtime остаётся **01028e7**, колонка при проверке
ready/capture_connected. Рабочая ветка до этой правки — 529e03c; чужие изменения
AGENTS.md и raw USB recorder сохранены. Сервер и прошивка не обновлялись.

Owner выбрал другой экран ожидания: пейзаж + часы + дата + погода, лицо появляется
при обращении. В существующий DeviceRenderer добавлен режим **clock_weather**
и пункт выбора в существующих настройках. Сохранённые профили не мигрируют
молча: прежнее значение face остаётся прежним. Таймер имеет приоритет, listening
показывает лицо. Фон — локальная векторная композиция, без Image API.

Браузерный кандидат использует только полученную текущую погодную карточку
настроенного дома, максимум 30 минут от observed_at. Прогнозы и другие города
не меняют standby weather; смена профиля сбрасывает кэш. Часовой пояс берётся
из текущей карточки дома, если он есть, иначе используется браузерный. Без
свежих данных нет выдуманной температуры. **Периодическое обновление погоды в
standby пока не подключено**: это следующий шаг через общий источник/кэш Brain,
не через оплачиваемый голосовой сеанс.

Картинки в native Sophia остаются незавершёнными: серверный resolver и подача
актуальных expert sentences в visual worker есть, но v421 не поддерживает
согласованный asset decoder/render ACK. Gateway честно фиксирует
device_visual_protocol_missing. Наличие найденного изображения не означает
показ на LCD. В браузерном renderer decode/presented callbacks уже существуют.

Проверки: **51 pytest PASS**, два Node набора PASS (новые standby guards и
существующий device UI). Новый вариант отрисован настоящим headless Edge и
визуально просмотрен в 240×240. Это браузерный paint, не физическая колонка.
[Предпросмотр](evidence/sophia-standby-preview-20261129.png): погодные значения
синтетические, явно подписаны; данные семьи и разговоров не использованы.

На колонке новый режим **не установлен**, последняя подтверждённая прошивка —
0.4.21 (повторная USB-проверка версии 29 ноября не проводилась). Не было
flash/OTA/NVS, изменения допусков или платных developer-вызовов. Действует
предыдущее прямое ограничение Owner «Не перепрошивай устройство». Аппаратный
патч/сборка ещё не подготовлены: сперва требуется перенос композиции и снабжение
реальными home-weather snapshots, затем безопасная аппаратная приёмка.

## Установлено: семантическая длительность таймера, 25 ноября 00:33 BRT

Серверный runtime **`01028e72c1e4d39174d06ad78dd6bb060d1bfd8f`** установлен
после idle/ownership проверки и 25 WAL-aware резервных копий. Колонка снова
**ready/attached/capture_connected**. Прошивка остаётся 0.4.21; grants, policies,
profiles, ledger, timer/archive rows и чужой WIP сохранены. В архиве 14 turns,
26 messages, backlog 0. Оба адреса админки возвращают 200; диагностический
журнал включён, dropped_events=0, error=null.

Исправлен подтверждённый отказ timer_duration_source_mismatch при ясной
длительности и другой формулировке команды вне quick grammar. Проверка исходной
ASR из журнала локально с четырьмя равнозначными аргументами теперь возвращает
60 секунд. Это не новый разговор с моделью и не физическая приёмка ASR.
Пользовательская расшифровка в GitHub не публиковалась.

Бесплатный Windows gate: **1967 passed, 2 skipped**, 84 файла, 349.56 s.
Финальные ограничения semantic parser/action/source — **155 passed**;
последняя проверка parser + error output — **87 passed**, включая добавленные
после старта общего прогона случаи. Числа перекрываются. Новый native сценарий
с временной SQLite создаёт один минутный таймер и replay без дубликата; неверное
значение не создаёт таймер. Платных developer-вызовов нет.

Подготовлен точный source-only откат трёх файлов к ba89a52:
`HOST-INTEGRATOR-private/SEMANTIC-TIMER-ROLLBACK-20261125.txt` и pinned
`semantic_timer_rollback_install_20261125.py`. Живые БД/ledger не откатываются.
Нового голосового аппаратного прогона исполнителем не было. Саму ошибку ASR
и прежний firmware cold-connect этот серверный патч не исправляет.

[Доказательства без текста разговора](evidence/sophia-semantic-timer-duration-20261125.json).

## Минутный таймер: найден точный отказ 25 ноября, серверный кандидат

Журнал около 00:20 BRT подтвердил: ASR неверно назвала объект команды, но
сохранила ясную длительность; модель вызвала timer_action/start с проекцией
аргумента 60 секунд. Сервер вернул executed=false,
timer_duration_source_mismatch. Это реальный отказ сопоставления, не отсутствие
сервиса или требование к пользовательскому формату. Дословная форма аргумента
не сохранена, есть только её проверенная числовая проекция.

Предыдущая проверка равнозначности сначала требовала разобрать всю фразу как
известную quick-команду, затем требовала буквальную подстроку. При другом
существительном этого было недостаточно. Теперь native инструмент независимо
проверяет полную завершающую длительность после прямой просьбы и сравнивает
секунды; тот же путь используется без optional duration_text. Quick routing
не расширялся, неизвестные слова не заменяются на «таймер».

Исходная запись дополнительно проверена локально: четыре равнозначные формы
аргумента дают 60 секунд, без создания таймеров и без вызова моделей. В
публичных тестах только синтетические примеры. Сохранены проверки альтернатив,
цитат, отрицаний, предыдущих чисел, текущего хода, Stop/mute/ACL и idempotency.
При оставшемся mismatch результат честно сообщает о неточно расслышанной
просьбе; инструкция запрещает требовать специальный формат и обещать действие
до исполнения. Сам ASR этим изменением не исправлен.

[Аудит причины и исправления](audits/sophia-semantic-timer-duration-20261125.md).
Полный прогон и фактическая установка фиксируются ниже отдельным checkpoint.
Платных developer-проб и изменений прошивки/квот нет.

## Установлено: timer completion + журнал, 24 ноября 23:12 BRT

Фактический серверный runtime Brain/Gateway:
**`bd3a9cdbd5af1013e57f0545548d41de52a845c1`**. Прошивка прежняя
**0.4.21-dev-sophia-timer-v4**, flash/NVS не менялись. Колонка восстановила
ready/attached/capture; активного разговора при установке не было.

Старая сцена expired получила настоящий **accepted clear ACK** от платы:
rendered=false, native_framebuffer_invalidated. Это подтверждение удаления
timer overlay, не человеческая фотография LCD. История таймера сохранена;
повторный сигнал не запускался. Будущие завершённые таймеры показывают ноль
не более восьми секунд от deadline, затем возвращают лицо/следующий таймер.

Новый журнал реально записал timer_signal_metrics и timer_receipt: 8640 samples,
24 kHz, 660 Hz, peak 2200, RMS 1435.24, семь Opus пакетов. Diagnostics:
enabled=true, очередь 0, dropped_events=0, error=null, DPAPI, семь дней,
32 MiB, итоговые транскрипты разрешённой колонки; raw_audio=false.
Человеческая слышимость сигнала остаётся **неизвестной**.

До установки выполнены idle/ownership checks и **25 WAL-aware DB backups**;
политики, профили, финансовые журналы, timer/archive rows и чужой WIP сохранены.
Архив: 12 turns, 23 messages, backlog 0. Админка loopback и private HTTPS
возвращает 200. Платных developer-вызовов, изменений grants и прошивки нет.

Откат подготовлен приватно в
`HOST-INTEGRATOR-private/OBSERVABILITY-ROLLBACK-20261124.txt`: восстановить только
семь серверных файлов из d91d934 отдельным коммитом, затем pinned idle/backup
installer `observability_rollback_install_20261124.py` на этот новый SHA.
Живые БД и ledger не восстанавливаются из старого снимка. Откат не выполнялся.

[Доказательства без содержимого разговоров](evidence/sophia-timer-diagnostics-20261124.json).
Открытые аппаратные дефекты и визуальный gap перечислены в аудите ниже;
готовность всего продукта не заявляется по этому серверному обновлению.

## HOST-INTEGRATOR — завершение таймера и подробная диагностика, кандидат 24 ноября

Owner уточнил: при истечении таймера находился не рядом. Поэтому слышимость
сигнала **неизвестна**, а не признана неисправной. Исходные finished/display
receipts сохраняются без изменения.

Подготовлен серверный кандидат: expired показывается восемь секунд от deadline,
затем существующая команда clear возвращает лицо; другой running таймер имеет
приоритет. История, claims и квитанции не удаляются. Reconnect не возвращает
старый ноль. Для сигнала добавлены PCM/Opus метрики; настоящий бесплатный codec
roundtrip сохраняет ненулевой уровень, длительность и 660 Hz. Это не физическая
проверка динамика.

Расширен существующий DPAPI журнал: timer arguments/results/snapshots/receipts,
принятие ACK, сигнал, визуальная доставка, provider error type/param/fingerprint.
Статус diagnostics в lifecycle показывает очередь, пропуски и ошибки записи.
Opt-in этой колонки уже включён; срок семь дней, payload до 32 MiB. Сырой звук,
секреты и полные provider payload не записываются. Квоты не изменены.

Обнаружен существенный незавершённый путь: native v421 не имеет согласованной
доставки image asset/decoder/render ACK. Gateway раньше молча игнорировал
visual_response; теперь пишет конкретный device_visual_protocol_missing и
сохраняет лицо. Текущие разрешённые expert_sentence уточняют существующий
двухстадийный visual worker; отдельного генератора нет. Полный перенос атласа
на LCD и исправление firmware cold-connect остаются открытыми, flash запрещён.

Бесплатные проверки: **1925 passed, 2 skipped** в 83 файлах основного Windows
набора (452.03 s; native C++ skips остаются). После финального добавления
diagnostics — **87 passed** в четырёх затронутых наборах; Gateway isolation —
**127 passed**; focused timer/weather/journal — **68 passed**; три Node admin DOM
проверки PASS. В дополнительном широком сценарном прогоне обнаружен старый
запрет явно названного Sophia timer: ожидание приведено к новому контракту с
сохранением negative/quoted guards и повторно проверено в focused наборе.
Числа перекрываются и не суммируются. Платных developer-вызовов нет.

[Аудит десяти сценариев](audits/sophia-ten-scenario-product-audit-20261124.md)
привязан к существующим 400 карточкам/120 цепочкам и сохранённому style guide.
Это не заявление о готовности 520 интеграций. Установка и фактический SHA
фиксируются отдельной записью после idle/backup/readiness проверки.

## HOST-INTEGRATOR — первый реальный пяти­минутный таймер завершился, 24 ноября

После предыдущего сбоя Owner подтвердил первый успешный запуск. Журнал и SQLite
подтвердили **один таймер на 300 секунд**, executed=true, replayed=false; плата
подтвердила отображение running. Первая активация дала пустую ASR, следующая —
полный запрос. Commit таймера произошёл примерно через **1,33 s после успешной
расшифровки**. Два provider error появились до него, но не отменили действие;
точные коды старый фильтр не сохранил. Длительное «Слушаю» не было вычислением
длительности. Полная причина задержки ввода пока не устранена.

В **20:15:55 BRT** сервер отметил expired. К **20:15:57 BRT** доставка локального
сигнала получила **finished**; API подтвердил display=confirmed/signal=confirmed.
Сигнал не использовал STT/TTS/CLI/модель. На всём отсчёте исполнителем не было
перезапусков, изменений настроек, новых таймеров или платных developer-проб.
Owner подтвердил запуск и уточнил, что при истечении был не рядом. Слышимость
сигнала человеком НЕИЗВЕСТНА; программная квитанция её не подтверждает.

Brain остаётся **4a44ff6**, Gateway — **260eeb8**, плата — **0.4.21**.
Это успешный реальный timer action и аппаратные receipts, но не приёмка всех
режимов общения: холодное подключение, intermittent receive disconnects и
ошибочная промежуточная индикация остаются открытыми дефектами. Предыдущий раздел
ниже сохраняет контекст неудачной первой пробы, а не отменяет этот результат.

[Доказательства](evidence/sophia-timer-recovery-20261124.json).


## HOST-INTEGRATOR — ручная приёмка таймера заблокирована холодным стартом

После просьбы проверить полминуты Owner сообщил надпись «Связь задержалась».
Приёмка голос → таймер → LCD → сигнал **не пройдена**. Предыдущая ready/30s
проверка была только ограниченным транспортным наблюдением, не результатом
пользовательского сценария.

На той же v421 по USB обнаружен выход из unified host: selected=0,
protocol_ready=0, lan_capture=0 при Wi-Fi/enrolled/idle. Gateway зарегистрировал
legacy captures и реальные ошибки подключения локального LiveKit (connection
refused). В установленной линии firmware HostConnectDone при wake во время
подключения явно сбрасывает host/unified и вызывает старый StartGoBotTurn;
старый startup overflow отображает эту надпись. Это отдельный блокер от таймера;
точный первичный источник всех обрывов receive не доказан.

Выполнено серверное исправление **260eeb8**: явно включённая Sophia unified больше
не допускает silent legacy/LiveKit fallback при несовместимом hello. Нет создания
новой оплачиваемой сессии, запасного движка или изменения допусков. Сравнительный
legacy при выключенном unified остаётся прежним. **127 бесплатных тестов PASS**
в пяти затронутых наборах, включая запрет provider/legacy calls и quota writes
для несовместимых hello. Обновлён только Gateway в паузе с проверкой владения
процессом и неизменности policy/ledger; Brain остаётся **4a44ff6**.

Команда существующего volatile GOBOT_BWS_ON была принята платой и дала
selected=1/protocol_ready=1/lan_capture=1, но последующее устойчивое ready не
подтверждено. Это не физическое касание и не успешная голосовая проба.
Полностью исправленный cold wake требует отдельной проверенной firmware-правки;
её установка запрещена текущим Owner заданием и не выполнялась. Прошивка 0.4.21,
NVS и бюджеты сохранены. Новых платных модельных проверок нет.


## HOST-INTEGRATOR — естественные таймеры после эксперта, 24 ноября

**Установлено:** Brain `4a44ff6b2f2bec710ef25fcfe14192beff15a516`;
Gateway с диагностикой соединения — `854b7ad2436f06c951cdc321f5cbc60a0086f7ff`.
Прошивка остаётся **0.4.21-dev-sophia-timer-v4**, записи flash/NVS не выполнялись.
Админка: https://plan.tailffc57c.ts.net/sophia/settings/ — локальный и приватный
HTTPS адреса проверены. Master не менялся.

### Подтверждено журналом и базой

Найден нужный эпизод 13:24–13:28 BRT: вопрос о столице, принятая задача
Antigravity / gemini-4-argon-medium, окончание вычисления, затем прерывание озвучки.
Перед двумя десятиминутными командами режим уже был fast. Обе команды распознаны
правильно. Вызовы инструментов зарегистрированы; новых таймеров и квитанций нет.
Это не подтверждённое зависание в экспертном режиме.

Исторический журнал отбрасывал имя timer_action, аргументы и результат. Поэтому
точные аргументы и серверный код отказа этого эпизода не восстановлены. Отказ
буквальной проверки равнозначных длительностей воспроизведён на исходном runtime
бесплатно; это воспроизведение дефекта, а не выданные за оригинал аргументы модели.
Частная выборка эпизода зашифрована DPAPI на PLAN, в GitHub не опубликована.

### Исправлено и проверено

Перенесён и проверен кандидат естественных длительностей. Сервер независимо
сверяет секунды оригинальной реплики с равнозначным аргументом; отсутствие
необязательного duration_text не теряет названную длительность. Уточняющий ответ
использует только живой pending таймера, без чисел из чужой темы. Разговорные
формы, половины, составные значения, сокращения и обратный порядок поддержаны.

В постоянно выбранном экспертном режиме завершённая просьба таймеру исполняется
локально перед CLI. Выбор эксперта сохраняется; native-голос сообщает фактический
результат в существующем допуске. Для локального действия не создаются фиктивные
provider call IDs. Сохраняются проверки Stop/mute/нового хода, scope, настроек и
однократной записи. Диагностика хранит числовую длительность и allowlisted отказ,
без произвольного текста аргументов.

Полный прежний Windows-набор с новыми регрессиями: **1912 PASS, 2 SKIP**,
82 Python-файла; три DOM-набора админки PASS. Отдельная минимальная диагностика
Gateway: **109 PASS**. Пропуски — native-C++ проверки, не запущенные на Windows;
это не повторная сборка или физическая приёмка прошивки.

### Установка, память и устройство

Перед остановкой проверено отсутствие разговора, сделаны WAL-aware SQLite backups
с проверкой целостности и подготовлен source-only откат. Сохранены 72 policy,
23 usage DB, профильная DB, две конфигурации, ROOT 2 прежних WIP, HOST-A 64 WIP и
WakeNet 0 WIP. Таймерные и архивные таблицы до/после совпали. Developer model calls 0,
новых допусков/расходных лимитов нет.

Отдельно наблюдался обрыв приёма **плата → Gateway** в ожидании; диагностическое
различение сторон добавлено без изменения аудиопотока. Один обычный перезапуск
той же платы восстановил канал; физическая причина обрыва пока не доказана.
За последующие 30 секунд: **+502 PCM / +6 keepalives / +6 controls / 0 errors**.
Это ограниченное наблюдение, не гарантия долговременной устойчивости.

Плата подтвердила прежнюю v421, Wi-Fi/enrollment/idle; сервер — ready, attached,
unmuted, настройки применены. Поддержка timer display/signal подтверждена,
пустой snapshot имеет clear ACK. Реальная голосовая команда → видимый countdown →
слышимый сигнал человеком после исправления **ещё не принята**.

Постоянный архив реально содержит **11 ходов / 21 сообщение / 3 блока**, backlog 0.
Прерванный экспертный ответ есть как heard=true / complete=false; полный ответ
не объявлен услышанным. Рабочая память сохранена и восстановила **12 обменов**.
Полноценные долговременные смысловые сводки архива, просмотр разговоров и дальнейшие
пункты P1/P2 остаются отдельной работой; в это исправление не включены.

Откат выполняется только в паузе:
`.venv\Scripts\python.exe C:\Users\PLAN\gobot\HOST-INTEGRATOR-private\timer_server_rollback_20261124.py --execute`.
Скрипт проверяет текущую версию/владение процессами, восстанавливает только шесть
серверных файлов из 992039c отдельным коммитом и перезапускает прежние службы.
Живые SQLite/ledger/policy не восстанавливаются из backup. Сам откат не выполнялся.

[Разбор](audits/sophia-natural-timer-duration-20261124.md) ·
[Доказательства](evidence/sophia-timer-recovery-20261124.json).

Ниже — предыдущие исторические checkpoints.


## Кандидат исправления таймеров — 24 ноября, не установлен

Отчёт владельца: после ответа эксперта не сработали повторные голосовые команды таймера. Последний диалог и конкретный отказ по журналу пока не проверены: исчерпан лимит Desktop Commander. Подготовлена отдельная ветка `fix/sophia-natural-timer-duration-20261124`: полная длительность из текущей реплики, равнозначные нормализованные аргументы, дополнительные разговорные формы, общий маршрутизатор и инструкции. 62 локальные проверки парсера прошли; серверные регрессии, Windows gate, приёмка и установка остаются открытыми. [Разбор и границы проверки](audits/sophia-natural-timer-duration-20261124.md). Этот кандидат не изменял PLAN, прошивку или учёт; предыдущий подтверждённый статус ниже сохраняется.

## HOST-INTEGRATOR — постоянный архив установлен и включён, 24 ноября 07:30 BRT

На PLAN установлен и загружен runtime
**`992039c88cb0453acceafd7156e54fbdbbee0d0f`**. Постоянный архив разговоров этой
колонки **включён**: запись новых разговоров — да, использование в ответах — да,
срок — **до удаления** (`retention_days: 0`), календарный часовой пояс —
`America/Sao_Paulo`. Одна подтверждённая операция применила revision 1 /
generation 1. Настройка совпала в SQLite, API, обеих owner-панелях и активном
Direct flow; `read_effective=true`, ошибок архива нет.

### Что изменилось для разговора

Рабочие 12 часов и постоянный архив имеют разные политики. Истечение рабочего
окна не удаляет архив. Сохраняются принятые вопросы и подтверждённый
воспроизведённый текст ответов. Локальный поиск по теме и датам подключён к
параллельной проверке **каждого вопроса**, без обязательного «помнишь» и без
ожидания архива перед быстрым ответом. Найденная история может дополнить ответ
через существующий механизм, максимум одним поздним дополнением. Архивные
тематические блоки — выдержки с источниками, а не новый платный LLM-сводчик.

Управление находится в
[«Люди и память» → «Архив разговоров этой колонки»](https://plan.tailffc57c.ts.net/sophia/settings/#/privacy):
отдельные переключатели записи и использования истории, срок, часовой пояс,
счётчики, даты покрытия, статус ошибок и подтверждаемая очистка. Это управление
архивом; просмотр полных текстов разговоров на странице не добавлен.

### Установка и проверки

Локально **1829 PASS, 1 Windows-only SKIP**, на PLAN **1828 PASS, 2 native-C++
SKIP**. Проверены одинаковые 80 Python-файлов и все три DOM-набора в обоих
окружениях; **102 проверки служебных скриптов прошли**. Независимый review
завершён, выявленные ошибки исправлены. Проверены резервные копии, восстановление
их копий, изолированный source rollback/reapply и additive SQLite migration.
Старые строки архива, таймеры и квитанции сохранены. Сохранены три worktree/WIP,
72 политики, 23 usage DB, 1 profile DB, 2 config и прежняя политика рабочей памяти.

Финальный postcheck в **07:30:16 BRT** прошёл: ready, capture connected, attached,
unmuted, generation allowed; активных turns/streams/inputs 0, ошибок Gateway 0.
За 15.143 s — **+249 PCM packets / +3 keepalives / +3 device controls**.
Учёт расходов не изменился, новых модельных вызовов исполнителя 0. Настройки
разговора подтверждены провайдером. Прошивка v421 и выбранный эксперт ARGON_DEEP
сохранены; установка архива плату не прошивала. Исходники опубликованы в feature
и integration; master не объединялся.

### Фактическое покрытие и оставшиеся границы

На снимке включения архив содержит **0 разговоров / 0 сообщений / 0 блоков**;
очередь пуста. Сохранение начинается с новых подходящих разговоров после
включения. Старые диагностические журналы не импортированы; прежние пропущенные
разговоры не восстановлены. Текущая рабочая память тоже пуста: 0 exchanges,
`persisted=false`, ошибок нет. Её политика 12 h / persist / summarize /
background / supplement сохранена; наличие старого активного checkpoint сейчас
не утверждается.

Неподтверждённый или прерванный быстрый аудиоответ не записывается целиком как
услышанный; возможен сохранённый вопрос без ответа. Архив — текст SQLite под
Windows ACL, без отдельного шифрования и без сырого аудио. Голосовое действие
«не запоминай» ещё не подключено; запись выключается в админке. Полнотекстовый
поиск не гарантирует поиск по всем синонимам. Живая проверка качества ответов,
видимого countdown и слышимого сигнала человеком не выполнялась.

[Контракт и аудит](audits/sophia-persistent-archive-20261124.md) ·
[Доказательства установки и включения](evidence/sophia-persistent-archive-20261124.json)

Ниже сохранены хронологические снимки предыдущих этапов; текущий статус указан
в разделе выше.

## HOST-INTEGRATOR — прошивка таймера 0.4.21 установлена, 24 ноября 06:49 BRT

После отдельного разрешения владельца на этот конкретный образ на прежнюю
Spotpear установлена **`0.4.21-dev-sophia-timer-v4`**, **3 701 840 байт**, SHA256
`2e0898e708728973561f3920ddcbebc3c744a488bbf8cac95c72b62891edd68b`.
ROM подтвердил соответствие прежнего v420 для отката и записанного v421.
Записан только app по `0x20000`; partition/OTA metadata совпали до и после.
NVS, inactive app и assets не записывались; NVS и полный flash не читались.
Свежие USB identity, flash 16 MB, security state и три прежние factory backups
проверены. Точный v420 rollback сохранён.

Первый запуск остановился **до app installer и до записи**: esptool вывел
одинаковый зарегистрированный MAC дважды, а проверка ожидала одну строку.
Обе строки соответствовали одной нужной плате. Проверка исправлена только для
повтора того же MAC; другой MAC по-прежнему запрещён. Исходные receipts сохранены,
следующая отдельная попытка закреплена за точным хэшем доказанного отказа до
записи. Неизвестная или частичная запись никогда не повторяется автоматически.

Установка и metadata postcheck **PASS**. UART подтвердил новую версию,
Wi-Fi/enrolled/idle; после восстановления прежнего Gateway — ready, capture
connected, attached, unmuted, generation allowed. За 14.302 s: **+167 PCM /
+2 keepalives / +3 device controls**, ошибок 0. Голосовой сеанс подтвердил
обновлённую capability revision при прежней settings revision. Теперь
`display_supported=true`, `signal_supported=true`, `capabilities_received=true`.
Пустой снимок дал настоящий `clear` ACK от native renderer. Это подтверждает
маршрут, но не видимые цифры и не слышимость человеком: display/signal остаются
`unconfirmed` до фактической работы таймера и физической приёмки.

**147 проверок установщиков прошли**, независимый review завершён. Сохранены
три worktree/WIP, настройки, working-memory checkpoint и policy, все usage rows;
учёт не изменён, новых модельных вызовов исполнителя 0. Brain runtime остаётся
`b2a19f9946e7d99a4b91b94bed97b40b828b717d`; серверный код не перезапускался.

На момент этого этапа владелец также поручил реализовать постоянный архив
разговоров. Его последующая установка и включение подтверждены в разделе
07:30 BRT выше; рабочее окно 12 h остаётся отдельным слоем памяти.

[Квитанция установки и границы проверки](evidence/sophia-timer-v421-install-20261124.json).

## HOST-INTEGRATOR — умения и таймеры установлены на сервере, 24 ноября 01:13 BRT

На PLAN загружен runtime **`b2a19f9946e7d99a4b91b94bed97b40b828b717d`**. В **01:13:59 BRT**
проверены устройство и оба адреса админки: transport ready, capture connected,
attached, состояние `ready`. За 14.806 s подтверждены
**+167 PCM packets / +2 keepalives /
+2 device controls**; gateway error отсутствует.
Голосовой сеанс подтвердил фактическую revision новых инструкций.

### Что доступно владельцу

В [админке](https://plan.tailffc57c.ts.net/sophia/settings/#/voice), раздел
«Правила разговора и умения», можно сохранить пожелания к общению (до 1500
символов) и включать время/дату, таймеры, погоду, вычисления, обращение к памяти,
эксперта и изображения. Это прежний профиль колонки, owner-only с revision и
idempotent operation ID. Изменения применяются к голосовому сеансу во время
паузы с настоящим ACK. Запрещённое умение блокируется перед исполнением даже
при устаревшей инструкции. Тексты пожеланий не попадают в статус и журнал.

Разговорная модель знает текущий реестр и может вызвать действие в любой обычной
реплике. Успех объявляется по результату операции. Телевизор пока не подключён;
переключатели не дают новых интеграций, прав или финансовых допусков.

Direct получил `timer_action`: поставить, узнать остаток, отменить. Длительность
берётся из текущей реплики. Повторный native/generic вызов не создаёт второй
таймер; Stop/Mute, новая реплика, owner disable и смена scope проверяются до
commit и отправки результата. Срок сохраняется на сервере, истечение отмечает
фоновый worker. Завершённый таймер сохраняется до явного удаления, в том числе
после 48 h и перезапуска. Максимум текущих таймеров — 16 без скрытого вытеснения.

Gateway получил локальный сигнал 660 Hz / 360 ms. Он не вызывает модель, STT,
TTS или followup, ждёт свободного канала и соблюдает реальные StopACK/DMA границы.
Запоздавший более чем на 120 s сигнал подавляется; неизвестная попытка не
повторяется. Сроки сохраняются, но физическая доставка требует связи с сервером.

### Проверки и сохранность

Локально **1636 PASS, 1 Windows-only SKIP**;
на PLAN **1635 PASS, 2 native-C++ SKIP**.
Одинаковые 73 Python-файла; обе Node DOM fixtures прошли в обоих окружениях.
Native C++ control/render проверки с ASan/UBSan и полный ESP32-S3 build прошли
на Linux. Все 98 проверок служебных скриптов прошли; независимый review завершён.
Живой модельный ответ, видимый LCD и слышимость человеком этим не подтверждены.

Перед установкой проверены backups/restore-copy и source rollback/reapply.
Сохранены все три прежние копии: ROOT 2 WIP, HOST-A 64 WIP, WakeNet 0 WIP;
72 политики, 23 usage DB, 1 profile DB, 2 config и memory policy. Новая SQLite
схема строго additive; старые таймеры и receipts не присваиваются новому scope.
Первый preflight завершился до restart из-за неточного числа рабочих копий;
исправленная проверка защищает все три с точными HEAD. Windows gate повторён.
Developer model calls 0; настройки владельца и допуски не менялись.

### Физический экран: образ готов, установка ожидает отдельного разрешения

На устройстве остаётся **0.4.20-dev-sophia-duck-v4**. Текущий реестр показывает
timer display `unavailable`, signal `unconfirmed`. Локальный маршрут сигнала
подключён; его фактическое звучание ещё не проверялось.

Полностью собрана **0.4.21-dev-sophia-timer-v4**, **3 701 840 байт**, SHA256
`2e0898e708728973561f3920ddcbebc3c744a488bbf8cac95c72b62891edd68b`.
Esptool checksum/validation hash valid; свободно 426 928 байт app slot.
38 исходных hashes, 31 protected source, 6 binary assets и SDK config проверены;
WakeNet/AEC, audio capture, touch/mute и duck сохранены. Образ передан на PLAN
по существующему private Taildrop и сверен там; точный v420 rollback также готов.

**Flash/OTA не выполнялись.** В AGENTS прошивка отключена по умолчанию; прежние
исключения относятся к конкретным старым образам. Для этого v421 требуется
отдельное разрешение владельца. Экранный countdown и физическая приёмка остаются
после установки. Постоянный архив прошлых дней также ещё не завершён;
действующая рабочая память 12 h и её сохранённый checkpoint сохранены.

[Контракт и аудит](audits/sophia-live-skills-timers-20261124.md) ·
[Доказательства](evidence/sophia-live-skills-timers-20261124.json)

## HOST-INTEGRATOR — разговорная смена режима установлена, 23 ноября 23:47 BRT

На PLAN загружен runtime **`150ec61a3b098dd669a47db83acae2fbc747cec9`**.
Финальная проверка в **23:47:46 BRT**: ready, capture connected, attached,
микрофон включён, активных turns/streams/inputs/experts 0, ошибок 0. За 14.125 s:
**+249 PCM packets / +3 keepalives / +3 device controls**. Установка прошла
без отката; feature и integration опубликованы, master не объединялся.

### Поведение для пользователя

Разговорная модель Direct получила настоящий инструмент `conversation_mode`:
она понимает смысл просьбы и вызывает серверное действие. Фиксированная фраза
не обязательна; прежний точный локальный обработчик также сохранён.

- Постоянный expert/fast можно выбрать отдельно или вместе с вопросом.
- Уже распознанный текущий вопрос передаётся эксперту без повторного STT.
- «Проверь предыдущий вопрос» использует точный разрешённый источник из текущего
  диалога; новая инструкция сохраняется отдельно от самого вопроса.
- Разовая экспертная перепроверка сохраняет выбранный разговорный режим.
- Модельный выбор без задачи получает одно короткое native-подтверждение
  фактического результата: tools disabled, максимум 384 output tokens,
  прежний бюджет текущего разговора. При handoff говорит существующий диктор.

Запрос инструмента привязан к текущей реплике, версии входа, транспорту,
выбору режима и области разговора. Дубликаты и поздние запросы после Stop,
Mute, нового вопроса или переподключения не выполняются. Отмена старого fast
response не отменяет принятую экспертную задачу. Mode selected и accepted job
отражаются отдельно; неуспешный запуск не объявляется успешным.

Содержательный вопрос сохраняется и после отказа запрошенного исполнителя.
Неясный или повреждённый источник даёт явный отказ, а не более старую тему.
Модель не задаёт произвольный task, профиль, разрешение или идентичность.
Названный Codex не подменяется Argon; обсуждение Codex как предмета вопроса
не меняет исполнителя. Собственное предложение модели продолжает требовать
настоящую следующую реплику согласия.

### Фактический эксперт, проверка и границы

**Эксперт: ARGON_DEEP / Antigravity / `gemini-4-argon-medium` / medium;
диктор: `gpt-realtime-2.1-mini`, голос marin.** Текущий grant и выбор владельца
сохранены. Codex установлен, но его профили не разрешены этим permanent scope.
Остаток провайдерской квоты и реальный модельный ответ сейчас не проверялись.

Локально **999 PASS + 1 Windows-only SKIP**, 41.81 s; на PLAN **1000 PASS**,
203.08 s, одинаковый набор из **58 файлов**, включая **72 новые регрессии**.
Независимый review завершён. Проверены реальная внутренняя передача задачи,
временные ledgers, диктор/playback с синтетическими внешними провайдерами,
гонки, контроль источника и принятая задача → Stop/Mute/detach+reattach.
Перед установкой выполнены backups/restore-copy и source rollback/reapply.
Сохранены WIP ROOT/HOST-A, 72 политики, 23 usage DB, 1 profile DB, 2 config,
исходный memory policy и восстановленные 2 временных обмена. Расходы не выросли;
production expert attempts/STT/TTS operations остаются 0.

В старом runtime до установки наблюдался восстановленный ready transport с
устаревшим state=disconnected. После двух подтверждённых idle snapshots
штатный Stop согласовал состояние; deployment guards не ослаблялись.
После новой установки gateway errors 0. Это восстановление текущего состояния,
а не заявленная отдельная переработка будущего reconnect lifecycle.

**Живая интерпретация естественных формулировок и физическая озвучка этой
доработки ещё не проверены.** Developer model calls 0, firmware/grants не менялись.
В уже выбранном простаивающем expert ввод идёт STT→CLI; отдельный семантический
fast classifier туда не добавлен, прямые команды возврата сохранены.

[Аудит и контракт](audits/sophia-conversation-mode-action-20261123.md) ·
[Доказательства установки](evidence/sophia-conversation-mode-action-20261123.json)

## HOST-INTEGRATOR — голосовой эксперт исправлен и установлен, 23 ноября 17:28 BRT

На PLAN загружен runtime **`9d8b2a73bf9446644923d68cd0b3d88593224625`**.
Финальная проверка в **17:28:24 BRT**: ready, capture connected, attached,
микрофон включён, активных turns/inputs/experts 0, ошибок 0. За 14.08 s:
**+167 PCM packets / +2 keepalives / +2 device controls**. Установка прошла
без отката; feature и integration опубликованы, master не объединялся.

### Причины и исправления

Последняя просьба около **16:45 BRT** об экспертном режиме уходила обычной
Realtime-модели: серверный перехват голосовой смены режима отсутствовал.
Новый строгий parser проверен на той же финальной ASR-реплике внутри PLAN:
результат `expert`. Домашний текст в Git и за пределы PLAN не переносился.

Исправлены также две обнаруженные интеграционные ошибки: завершение экспертного
звука теперь связано с текущим вопросом его job; ExpertJobs передаёт исходный
`offer.owner_test_binding`, а не производный client ID, ошибочно выглядевший
для board budget как привязка телефона. Проверки разрешений не ослаблены.
Постоянный temporary board budget теперь проходит полный mocked запуск,
а настоящий чужой binding по-прежнему отклоняется.

Полные голосовые команды, включая вежливое «можешь… пожалуйста», выбирают
режим до обычной генерации. Вопросы о режиме, отрицания, цитаты и поздние
конфликтующие ASR не переключают его. Более новый выбор в панели отменяет
ожидающую голосовую команду. **Явный expert остаётся выбранным** для следующих
ручных wake; после ответа ждёт новое обращение без автоматического STT/CLI.
Разовая задача эксперту из fast сохраняет fast follow-up. Stop и команда
возврата в обычный режим выбирают fast. Отдельной голосовой генерации или
нового физического LCD-индикатора для подтверждения смены режима не добавлено.

### Фактическая модель и проверка

**Эксперт: ARGON_DEEP / Antigravity / `gemini-4-argon-medium` / medium;
диктор: `gpt-realtime-2.1-mini`, голос marin.** Выбор Google CLI сохранён после
поручения владельца 19 ноября при исчерпанной тогда квоте Codex. Codex установлен,
его metadata/isolation readiness подтверждён, но текущий permanent board scope
не разрешает Codex-профили. Остаток провайдерской квоты сегодня не проверялся.

Локально **927 PASS + 1 Windows-only SKIP**, 43.69 s; на PLAN **928 PASS**,
175.84 s, одинаковый gate из **56 файлов**, включая настоящий DPAPI и 59 новых
регрессионных случаев. Проверены real DirectSession/ExpertJobs/formatter/
playback handlers с синтетическими внешними CLI/TTS, обе схемы продолжения,
Stop/Mute/гонки, browser Owner Full Test, чужие binding и прежняя память.
Независимая проверка кода пройдена. Перед установкой выполнены backup/restore-copy
и source rollback/reapply. Сохранены WIP ROOT/HOST-A, 72 политики, 23 usage DB,
профиль, конфигурация и отдельная политика рабочей памяти; восстановлены два
доступных обмена памяти без ошибки. Firmware остаётся `0.4.20-dev-sophia-duck-v4`.

**Платных developer model/CLI/STT/TTS запросов — 0**, расходные журналы не
изменились. Полная живая экспертная речь на этой конфигурации остаётся ручной
проверкой владельца; программный gate не является акустической приёмкой.

[Разбор](audits/sophia-expert-voice-mode-20261123.md) ·
[проверочное свидетельство](evidence/sophia-expert-voice-mode-20261123.json).

## HOST-INTEGRATOR — рабочая память установлена, 21 ноября 18:29 BRT

На PLAN загружен runtime **`97514bedf9b9c4163cc4ab7844eda66a7ea5ff91`**. Финальная
проверка в **18:29:39 BRT** подтвердила физическую готовность: ready, capture
connected, attached, microphone unmuted, активных inputs/turns/experts 0,
ошибок 0. За 12.62 s получено **+166 PCM packets / +2 keepalives /
+2 control messages**. Колонка готова к обычному разговору.

### Что включено

- Рабочая память **на 12 часов** с зашифрованной копией Windows DPAPI в
  существующей Brain SQLite и восстановлением после перезапуска. Предел
  объёма — 128 обменов в одном контексте. Вопрос сохраняется и при прерывании
  ответа; неуслышанный ответ не выдаётся за состоявшееся обсуждение.
- Параллельный поиск связанного контекста **на каждый обычный вопрос**, без
  обязательного «помнишь». Первый ответ не ждёт поиска. Быстрый пакет
  передаётся до генерации; подтверждение обрабатывается без блокировки reader.
- Полезный поздний контекст может дать **одно короткое продолжение того же
  ответа после окончания основного звука**, до 384 выходных токенов, без
  инструментов, через прежний допуск и учёт. Stop, новый вопрос, исправленная
  реплика, смена транспорта или прав отменяют устаревшее продолжение.
  Если обычное продолжение инструмента уже использовало контекст, лишнего
  третьего ответа нет. Неподтверждённая доставка контекста не разрешает речь.
- Смысловые блоки целей, условий, решений, открытых вопросов и сведений:
  один ограниченный worker gpt-6-luna, после четырёх новых завершённых обменов,
  **не более 2000 токенов/сутки и 10% подтверждённых токенов разговора**.
  Проверяются реальные источники, цитаты, числа, отрицания и версия контекста;
  нет автоматических повторов или сброса неизвестных расходов.
- Длинный последний обмен больше не обнуляет replay. Доступная текущая
  беседа используется без PIN; закрытый личный архив сохраняет прежний ACL.

[Админка памяти — раздел «Приватность»](https://plan.tailffc57c.ts.net/sophia/settings/#/privacy)
проверена через локальный адрес и private Tailscale HTTPS. Доступны срок
1/4/12/24 часа, восстановление, поиск, дополнения, сводки, состояние и явная
очистка. Отключение удаляет и ещё не загруженную копию после перезапуска;
очистка заменяет provider transport. Действия разрешены только для свободной
привязанной колонки. Диагностика не экспортирует тексты или memory scope IDs.

### Проверка и сохранность

**774 PASS + 1 Windows-only SKIP локально, 27.83 s; 775 PASS на Windows PLAN,
144.58 s**, одинаковый gate из 49 файлов. На PLAN прошёл настоящий DPAPI
restore/clear; также проверены реальные локальные ASGI/WebSocket со Stop
при ожидающем поиске, однократность дополнения, гонки, отмена и прежние
voice/tool/budget/ACL сценарии. DOM/state тест админки PASS локально и на
Windows; точные обслуживаемые web assets проверены по байтам.

Перед установкой проверены backup/restore-copy баз и точный source rollback /
reapply. Сохранены WIP ROOT/HOST-A, **72 прежние политики, 23 usage DB, один
профиль**, owner grant и учёт. Добавлена отдельная привязанная политика
рабочей памяти; прежние разрешения не переписаны. Установка прошла без отката;
feature и integration опубликованы, master не объединялся, draft PR сохранён.

Firmware остаётся `0.4.20-dev-sophia-duck-v4`. Исполнитель не запускал платных
модельных ответов, домашних реплик/звука не экспортировал. Сразу после
установки рабочая память пуста: она начнёт наполняться новыми вопросами;
`persisted=false` при source_count=0 не является ошибкой. Уже утраченный
разговор не восстановлен из отладочного журнала. Живая акустическая оценка
нового вспоминания владельцем ещё не выполнена; визуальная Chromium-проверка
в облачном executor недоступна, функциональная DOM-проверка выполнена.

[Изменения и ограничения](audits/sophia-working-memory-20261121.md),
[проверочное свидетельство](evidence/sophia-working-memory-20261121.json).

## HOST-INTEGRATOR — аудит памяти завершён, 21 ноября

Проверены GitHub `d8e592245fb9a40dd5ed183514d7aec567dcb67d`, установленный
runtime **`43bcb62032ccb36bc7252f91746d6d979e0368ce`** и разрешённый журнал PLAN.
Это **аудит и план**, исправления памяти ещё не установлены.

Исходный завершённый разговор о бензине был в **15:14 BRT**, возврат к нему —
в **17:02:57 BRT**. Между ними Brain перезапускался при предыдущем исправлении
звука; transient RAM прежнего процесса не восстанавливается. Прошло также
более часа — за пределами серверного replay. В записанном ответе нет
`tool_request` / `tool_result` или PIN-отказа. Отрицание долговременной памяти
не доказывает, что вся кратковременная память была удалена из проекта.

Direct действительно использует Memory + ContextManager и восстанавливает
доступный RAM-хвост при смене провайдерского транспорта. Но это до 6 завершённых
обменов моложе часа, затем 1500 токенов recent; RAM summary пустая. Эти пределы
не равны пределу всей истории ещё живого provider connection. Смысловые блоки
целей, условий, решений и открытых вопросов для временного native-разговора
не доделаны. Архивные source notes — выдержки, не полноценная semantic summary.

Отдельно воспроизведены ошибочный PIN-маршрут для части запросов о текущей
беседе, нулевой replay при длинном последнем обмене и исключение вопроса
вместе с прерванным ответом. **71 PASS**, бесплатные локальные mock-проверки;
это не live-проверка качества воспоминания модели. Владелец добавил требование:
быстрый ответ с параллельным поиском контекста **на каждый вопрос**, независимо
от слова «помнишь», с полезным дополнением текущего ответа. Одной передачи
найденного только для следующего пользовательского вопроса недостаточно.
Оно включено в проект следующего этапа, готовность не заявляется.

Аудит не менял production, firmware, квоты, срок хранения или доступ к личному
архиву. Живой runtime остаётся `43bcb620`, firmware `0.4.20-dev-sophia-duck-v4`.
Тексты анализировались на PLAN; наружу экспортированы только метаданные.
[Подробный аудит и приоритеты](audits/sophia-memory-20261121.md),
[числовое свидетельство](evidence/sophia-memory-audit-20261121.json).

## HOST-INTEGRATOR — тихое зависание исправлено и установлено, 21 ноября 15:39 BRT

На PLAN загружен runtime **`43bcb62032ccb36bc7252f91746d6d979e0368ce`**.
Финальная проверка в **15:39:41 BRT** подтвердила **ready / fast / available**,
`attached=true`, capture connected, microphone unmuted, активных inputs/turns/experts 0,
ошибок 0. Физическая Spotpear вновь готова к разговору.
[Админка](https://plan.tailffc57c.ts.net/sophia/settings/) доступна по прежнему private HTTPS.

Восстановлен **точный инцидент владельца** по разрешённому журналу PLAN и
числовой телеметрии gateway. Первый ответ завершился нормально. Во втором
в **15:14:30 BRT** сервер зафиксировал `output_backpressure` и отменил генерацию.
Колонка продолжала воспроизводить уже полученное до **15:14:44 BRT**, затем
замолчала: команда конца/отмены до неё не дошла, физический output owner
сохранился и экран остался в `speaking` («Отвечаю»). Это подтверждённая цепочка
событий, а не вывод только из исходников. Duck в этот момент выключен.

### Исправление в коде

- Прежняя общая очередь из 128 событий могла переполняться служебными
  событиями между ожидающими PCM-пакетами. Теперь единая FIFO имеет
  отдельный резерв **64 audio + 64 control**, общий предел прежний.
  PCM ожидает освобождения своего резерва; маркер конца сохраняет порядок.
  Неиспользуемые direct-клиентами `text_delta` остаются в прежних RAM
  событиях/журнале, без дублирования в голосовую очередь.
- Внутренний detach немедленно сигнализирует API вне очереди. API отменяет
  зависший writer, ограниченно пытается доставить cancel и закрывает настоящий
  WebSocket. Старое соединение освобождает capture lease после своего cleanup,
  поэтому не может отделить уже переподключившееся устройство.
- Отложенный PCM повторно проверяет attachment и владельца ответа до вставки
  и после ожидания. При настоящем зависании очереди действует предел 5 s;
  provider reader остаётся доступен для окончательного учёта usage.
- Gateway при закрытии Brain запрещает новые входы/аудио, будит pacing/credit
  и оставляет физический receiver живым до **2 s** для настоящего `stopped` ACK.
  Отсутствующий ACK остаётся неподтверждённым; закрытие device WS — резервный
  путь. Статус меняется на `disconnected`/`muted`, ложного playback finish нет.

Изменены [очередь](../services/brain/gobot/realtime_output_queue.py),
[DirectSession](../services/brain/gobot/realtime_ws.py),
[WebSocket API](../services/brain/gobot/realtime_ws_api.py) и
[gateway](../services/voice/sophia_connection.py).
Новые regression tests проверяют два ответа подряд, burst provider / paced
consumer, порядок PCM/end, переполнение control, блокировку настоящего
loopback ASGI, отмену/reattach и сохранение позднего usage без фиктивного
подтверждения услышанного. Проверка не использует платную модель.

### Проверка и установка

**575 PASS** локально за 19.96 s и **575 PASS на Windows PLAN** за 116.03 s,
полный gate из 35 файлов. Новый набор содержит **23 regression cases**.
Проверен exact-source rollback/reapply в изолированном checkout. Настоящий
loopback ASGI-тест блокирует отправку: даже недоставляемые cancel/close не
удерживают старый capture lease. При недоступном TCP close frame наблюдается
1006; при доступном канале серверная отмена завершает WS с 1011.

Первичное восстановление старого стека превысило первоначальные 100 s ожидания
физического reconnect. Устройство **самостоятельно подключилось позже**;
отдельная read-only проверка подтвердила готовность и полную сохранность.
USB reset и перепрошивка не понадобились; точная причина задержки не установлена.
Для установки нового исходника увеличено только окно наблюдения до 240 s,
без повторного start или ослабления критериев готовности. Новая установка
завершилась успешно за 96.48 s, производственный откат не потребовался.

Финальное наблюдение **12.047 s**: **+168 PCM packets / +2 keepalives /
+2 control messages**, phase ready, input closed в standby, ошибок нет,
`interrupt_pending=false`, `barge_duck_active=false`. Сохранены WIP ROOT/HOST-A,
72 policy файла, 23 usage DB, один профиль, две конфигурации и постоянный
owner terminal. Учёт не изменился. Feature и integration опубликованы;
PR #14 остаётся draft, master не объединялся.

Firmware **0.4.20-dev-sophia-duck-v4** сохраняется. Исполнитель не запускал
платных модельных ответов. Проверены код, настоящий локальный WS и физическая
готовность устройства; новый живой ответ/акустическая приёмка после установки
ещё не подтверждены. Домашние реплики и звук не экспортировались.
[Числовое свидетельство, результаты и хеши receipts](evidence/sophia-output-backpressure-20261121.json).
Последующий docs-only commit не требует перезапуска runtime.

## HOST-INTEGRATOR — правка общих знаний установлена, 21 ноября 07:27 BRT

На PLAN загружен runtime **`670aeeca3c023b32eab5f2926ace2355498a14b5`**. Финальная read-only
проверка подтвердила **ready / fast / available**, microphone unmuted,
capture connected, активных inputs/turns/experts 0, ошибок 0. Постоянный owner
terminal сохранён; [админка](https://plan.tailffc57c.ts.net/sophia/settings/)
доступна через прежний private HTTPS. Firmware **0.4.20-dev-sophia-duck-v4**
не изменялась. Откат не понадобился.

### Причина и исправление

Владелец сообщил, что на вопрос о самом быстром летательном аппарате София
ответила недоступностью проверки фактов. Точный журнал этой реплики не
восстанавливался. В исходном коде сам такой вопрос не требует внешней
проверки, но лишний вызов `gobot_tool` для нераспознанной операции возвращал
общий текст «функция пока не подключена». Отдельного явного правила для
прямого ответа по общим знаниям в инструкции не было. Это подтверждённый
дефект пути обработки, не доказанная последовательность конкретной сессии.

- Инструкции требуют сразу отвечать на обычные вопросы по общим знаниям
  текущей разговорной моделью, без обязательного инструмента или эксперта.
  Неоднозначное сравнение можно кратко разделить на категории. Готовый
  ответ про летательный аппарат в код не зашит.
- Лишний tool-вызов получает `no_matching_server_operation`, `executed=false`
  и доступность обычного разговора, без общего отказа и предложения
  эксперта. Этот результат не объявляет неизвестное действие выполненным
  и не подтверждает истинность фактов.
- Для информационной границы используется исходный транскрипт, если он
  доступен: модельные аргументы не могут добавить или убрать просьбу
  проверить источник. Точные проверки изменяющих команд сохранены.
- Явная проверка в интернете, текущие рекорды, последние релизы и вопросы
  с высокими последствиями сохраняют требование источника. Калькулятор
  и личная память используют существующие исполнители и права.
- «Сегодня расскажи самый смешной анекдот», «самый быстрый способ сложения
  дробей сейчас» и «проверь факторизацию» не считаются проверкой текущего
  рекорда/факта только из-за отдельных похожих слов.

Изменены [разговорные инструкции и обработчик](../services/brain/gobot/realtime.py)
и [оценка необходимости проверки](../services/brain/gobot/quality.py).
[Новые тесты](../tests/test_sophia_common_knowledge.py) исполняют production
handlers с mock transport, включая аргументы модели, память, расчёты,
таймеры, неизвестные действия, отмену и оба голосовых транспорта.

### Проверка и установка

**653 PASS / 118 subtests PASS** локально за 32.18 s; один тест исключён
из-за отсутствия локального `aiortc`, одно предупреждение зависимости.
**654 PASS / 118 subtests PASS на Windows PLAN** за 103.76 s, полный набор
из 21 файла, без этого исключения. Точный source commit прошёл изолированную
проверку rollback/reapply. Выполнен guarded idle restart существующего
стека, проверены local HTTP, private HTTPS и точные UI assets.

Финальное наблюдение 12.062 s: +166 PCM packets,
+2 keepalives,
+2 control messages; статус свежий, voice phase ready.
WIP ROOT/HOST-A, политики/допуск, профиль, конфигурации и накопленный учёт
сохранены. Новых модельных вызовов исполнителя **0**, домашнее аудио и
транскрипты не экспортировались. Feature и integration опубликованы;
PR #14 остаётся draft, master не объединялся.
[Результаты и хеши receipts](evidence/sophia-common-knowledge-20261121.json).

**Граница проверки:** это подтверждение кода, маршрутов, загруженного runtime
и готовности колонки. Новый живой ответ модели не запускался и не считается
проверенным. Общий интернет-поиск или новый сервис проверки фактов этим
изменением не подключён. Следующее обычное обращение владельца использует
обновлённую инструкцию; отдельное тестовое окно не требуется.

## HOST-INTEGRATOR — wake и временное приглушение установлены, 20 ноября 20:06 BRT

На PLAN загружен runtime **`0965de9fc4b95f418aeb7ea11699f8570fe601f6`**,
на физической Spotpear установлен app **`0.4.20-dev-sophia-duck-v4`**.
После установки: **ready / fast / available**, microphone unmuted,
capture connected, активных inputs/turns/experts 0, ошибок 0. Откат не понадобился.
Постоянный owner terminal и [рабочие настройки](https://plan.tailffc57c.ts.net/sophia/settings/) доступны.

### Реализованное поведение

- Только вход WakeNet во время playback переведён с FD + aggressive NLP на
  **AEC_MODE_SR_LOW_COST**. Модель Sophia, DET_MODE_95, idle gain, SDK и raw
  uplink сохранены. Это обоснованная коррекция обработки для распознавания;
  подавление ближней речи прежним NLP остаётся гипотезой причины пропусков.
- Принятый wake во время ответа временно уменьшает аппаратный уровень ES8311
  до **20% текущей пользовательской настройки**, затем запускает прежнюю
  немедленную отмену. Дополнительного таймера/задержки отмены нет.
- Громкость восстанавливается только после software + I2S DMA quiet, с учётом
  текущей настройки пользователя. Duck не пишет NVS и не включает микрофон.
  Очистка работает после fault/disconnect и перед новым ответом.
- Долгое касание 650 ms, повторный hold, короткое переключение и защита
  physical mute_revision сохраняются. Старый ответ не продолжает звучать
  фоном при передаче нового raw input; сохранён прежний quiet/cancel барьер.
- В диагностике доступны отдельные счётчики работы/срабатываний WakeNet во
  время ответа, пропусков и общего времени AEC + KWS. Прежний AEC counter
  сам по себе не доказывал, что детектор продолжает обрабатывать кадры.

### Проверка

**757 PASS / 1 platform skip** локально, **751 PASS / 7 platform skips**
на Windows PLAN, 50 файлов. ASAN/UBSAN исполняют настоящие C++ wake/codec/
restore handlers; подтверждены порядок attenuation → cancel, отсутствие
записи громкости в NVS, DMA-барьер и сохранение touch/mute. Изолированный
rollback/reapply исходников и точная обратная пара app проверены.

Приватная сборка: **3 700 240 bytes**, SHA256
`11956a9e4700c6c53f49ba03c3f3f12daae208d010c319305b2a9d704d52388e`.
38 baseline / 11 candidate / 27 protected source и 6 binary guards прошли;
модель встроена ровно один раз, SDK config совпадает. ROM подтвердил запись
только app slot 0x20000 и неизменные partition/OTA metadata; NVS не читался.

Аппаратный `--require-barge-sr` fixture: **PASS**, 8 шагов, ошибок 0.
При полном test playback подтверждены **25 новых mode-3 WakeNet кадров**,
25 AEC / 22 reference, combined max **18 433 us**. После всех шагов вместе
(включая отдельную отмену) — **42 WakeNet/AEC кадра**, combined max
**26 861 us < 32 000 us**, gaps 0, overruns 0, encode drops 0.
Минимальный наблюдённый input stack margin **1248 bytes**. Два authenticated
соединения / два capture epochs. Это реальный DSP/детектор/transport gate.

Финальное read-only наблюдение 12.065 s: +168 PCM packets, +2 keepalives,
статус свежий, `host_wake_mode=1` в standby, `interrupt_pending=false`,
`barge_duck_active=false`. WIP ROOT/HOST-A, 72 policy/proposal/activation
файла, 23 usage DB, профиль и две конфигурации сохранены. Учёт не изменён;
новых модельных вызовов исполнителя **0**, домашнее аудио/текст не экспортировались.
PR #14 остаётся draft; master не объединялся. Последующий docs-only commit
не перезапускает runtime.
[Подробные результаты и хеши receipts](evidence/sophia-wake-duck-deployment-20261120.json).

**Живая приёмка ещё не выполнена:** в fixture было 0 реальных wake-событий.
Он не доказывает распознавание именно голоса владельца поверх ответа,
отсутствие срабатываний на собственную речь или слышимое качество duck.
Проверка владельца: во время обычного ответа произнести «София», дождаться
передачи слова и задать новый вопрос; отдельно убедиться, что без обращения
колонка не прерывает сама себя. Счётчики теперь позволяют различить отсутствие
распознавания, отклонённый callback и фактическое приглушение.

## HOST-INTEGRATOR — голосовое перебивание не прошло живую проверку, 20 ноября

После установки 0.4.19 владелец сообщил: «София» во время текущего ответа
не перебивает речь; требуется приглушение. Это **не принято** как корректное
голосовое перебивание. Долгое/короткое касание и постоянный owner terminal
сохраняются. Рабочая версия пока runtime `24fef121e917`, app **0.4.19**.

Read-only снимок показывает 1200 AEC frames / 1180 reference frames,
**0 barge wakes / 5 barge taps**, encode drops 0. AEC обрабатывал playback,
но эта телеметрия не различает нераспознанное слово и отклонённый callback.
В существующем коде вообще нет отдельного duck: принятый wake сразу отменяет
ответ и ждёт физическую тишину. Каналы mic/reference, 16 kHz и сборка блоков
проверены по точному ESP-SR 2.6.2 и ES8311 — ошибки порядка не обнаружено.

Подготовлена **0.4.20-dev-sophia-duck-v4**: SR-обработка только для playback KWS,
временное аппаратное приглушение перед прежней отменой, восстановление после
software+DMA quiet и числовая диагностика работы детектора. FD + aggressive
NLP может повреждать ближнюю речь; это рабочая гипотеза, не установленная
акустическая причина. Модель Sophia, DET_MODE_95, усиление idle и raw host
uplink сохраняются. Новый app ещё не установлен. Платные модельные тесты
не запускались; домашний звук не записывался.
[Подробности наблюдения и первичный источник](evidence/sophia-wake-duck-investigation-20261120.json).

Кандидат собран приватно: **3 700 240 bytes**, SHA256
`11956a9e4700c6c53f49ba03c3f3f12daae208d010c319305b2a9d704d52388e`.
38 baseline / 11 candidate / 27 protected source и 6 binary guards прошли;
SDK config, модель и исходный raw host поток сохранены. Сборка 190.25 s.
Общий бесплатный gate: **757 PASS / 1 platform skip**, 50 файлов, 28.47 s.
Настоящие C++ wake/codec/restore handlers проверены под ASAN/UBSAN.
Следующий шаг — Windows gate точного commit, установка с сохранением
постоянного terminal scope и аппаратный SR gate. Последний проверяет
реальный прогресс WakeNet во время playback и совместное AEC+KWS время,
но не выдаёт синтетический тон за приёмку живого произношения.

## HOST-INTEGRATOR — wake/touch исправления установлены и проверены, 20 ноября 18:46 BRT

**На PLAN загружен runtime `24fef121e9170a5b6fb1f20ea29dc9557ab30d0c`,
на физической Spotpear установлен app `0.4.19-dev-sophia-touch-v4`.**
После установки подтверждено **ready / fast / available**, marin, capture
connected, microphone unmuted, активных вопросов и экспертов 0. Колонка
доступна для обычного использования; новых окон или ограничений не вводили.
Рабочая панель: [Tailscale HTTPS](https://plan.tailffc57c.ts.net/sophia/settings/).
PR #14 остаётся draft; master не объединялся.

### Исправленное поведение

- После одного имени «София» неопределённое первое ASR-слово больше не
  запускает ответ: захват сохраняется для настоящего вопроса. Недостоверная
  временная метка отдельно отмечается как неизвестная граница. Именованный
  вопрос в одной фразе не получает нового таймера ожидания; touch/interrupt
  и однословные последующие ответы сохраняются.
- Удержание **650 мс** выключает микрофон во всех состояниях, включая ответ,
  подключение и ожидание Stop ACK. Повторное удержание не включает микрофон;
  отпускание после hold не считается tap.
- Короткое касание переключает обычный/listening. Во время ответа оно
  останавливает ответ и запрашивает listening. Из mute оно включает
  микрофон и ждёт нового authenticated capture handshake перед активацией.
- Физический `mute_revision`, проверка перед отправкой и корреляция ACK
  запрещают старому unmute отменять новый hold. Поздние ready/listening
  подтверждения не отменяют физическое выключение или второе касание.

### Фактическая проверка и установка

Общий бесплатный gate: **697 PASS / 1 platform skip** локально и
**693 PASS / 5 platform skips на Windows PLAN**, 48 файлов, точный source
commit. Нативный C++ harness исполняет production handlers под ASAN/UBSAN.
Изолированный rollback/reapply исходников и точная обратная пара app проверены.

App **3 696 624 bytes**, SHA256
`6be635649b57e31ccf625efd05ca27ae1e2551c28cf66a6a049772cb1fb4f252`.
ROM проверил исходный app и запись нового app; partition/OTA metadata
совпали до/после, NVS не читался и не записывался. Записан только app slot
`0x20000`. Откат не потребовался. Сохранены исходная модель Sophia, 28
защищённых source paths, 6 binary assets и SDK config.

Cloud-free аппаратная fixture **PASS**, все семь шагов, ошибок 0:
whole/segment playback finish, аппаратный AEC/reference, граница нового
захвата, отмена DMA, остановка передачи микрофона при mute и новый capture
epoch после включения. Два authenticated соединения / два epochs.
AEC обработал **22 новых кадра, 21 с reference**, max **20 837 us < 32 000 us**;
минимальный наблюдённый input stack margin **1216 bytes**.

После возврата production Gateway короткое read-only наблюдение подтвердило
рост PCM-пакетов и keepalives, свежий статус и negotiated `mute_revision=0`;
ошибок нет, input закрыт в standby, `interrupt_pending=false`, encode drops 0.
Сохранены WIP ROOT/HOST-A, 72 policy/proposal/activation файла, 23 usage DB,
один профиль и две конфигурации. Учёт не изменился; платных модельных
вызовов исполнителя **0**, raw audio и домашние реплики не экспортировались.
[Подробное свидетельство и хеши приватных receipts](evidence/sophia-wake-touch-deployment-20261120.json).

Это аппаратная проверка транспорта/управления и программных гонок.
Новое живое произношение владельца, физический touch sensor и акустическое
качество речи после установки ещё не подтверждены. Для начального
неименованного вопроса при неизвестной временной шкале действует описанная
ниже консервативная эвристика; её нельзя считать акустическим распознаванием
границы имени. DMA underrun counter не добавлялся, нулевой encode drops
не означает доказанное отсутствие DMA underruns. Последующий docs-only
commit меняет паспорт/evidence и не требует перезапуска runtime.

## HOST-INTEGRATOR — исправление wake и касаний подготовлено, 20 ноября 18:34 BRT

Продолжение чата **Update status**. Последняя проверенная рабочая основа PLAN:
HEAD `abbd92b`, загруженный runtime `d3a1507`, app **0.4.18**. На этом checkpoint
новый код и app ещё не установлены. Действующее постоянное разрешение владельца,
учёт, настройки, master и незакоммиченная работа PLAN/HOST-A сохраняются.

Два эпизода **18:01:41 / 18:02:45 BRT** подтверждены существующим журналом:
после одного «София» первая финальная ASR-гипотеза содержала постороннее слово;
сервер запускал `response.create`. Поздняя/несопоставимая временная метка
ошибочно снимала проверку границы. [Свидетельство без домашних реплик](evidence/sophia-wake-touch-incident-20261120.json).

Подготовлен раздельный разбор неизвестной границы, одиночной неопределённой
активации и вопроса. Имя с вопросом обрабатывается сразу; сомнительный первый
фрагмент сохраняет захват и ждёт вопрос. Touch, прерывание и однословное
продолжение после ответа сохраняются. При неизвестной временной шкале
неименованный начальный вопрос требует минимум двух слов и 1450 мс уже
полученного аудио после detector callback. Это консервативная эвристика,
не акустическое доказательство и не дополнительный таймер ожидания.

App **0.4.19-dev-sophia-touch-v4**: hold 650 мс выключает микрофон во всех
состояниях; release после hold не создаёт tap; короткое касание переключает
обычный/listening и прерывает ответ. Физическая ревизия mute защищает от
запоздалого unmute, ready учитывает mute, а поздний listening ACK не отменяет
второе касание. На Gateway также защищены очередь отправки, PCM и корреляция
подтверждений. Исходные модель Sophia, PCM, AEC и аудиодрайверы сохранены.

Бесплатный общий gate: **697 PASS / 1 platform skip**, 48 файлов, 26.38 s.
Проверяется настоящий C++ код обработчиков под ASAN/UBSAN, а также гонки
ASR, wire-lock, mute/ACK и сохранение следующего вопроса. Финальная private
сборка прошла: **3 696 624 bytes**, SHA256
`6be635649b57e31ccf625efd05ca27ae1e2551c28cf66a6a049772cb1fb4f252`.
Проверены 36 исходных, 10 изменённых, 28 защищённых source и 6 binary guards.
Следующий шаг — native Windows gate точного commit, установка исходников,
app-only 0.4.18→0.4.19 с точным обратным образом и аппаратная fixture.
Исполнитель не запускал модельные разговоры и не записывал домашний звук.
Приёмка физических касаний и нового живого человеческого вопроса ещё впереди.

## HOST-INTEGRATOR — админка установлена на PLAN и доступна через Tailscale, 20 ноября 15:26 BRT

**Рабочая панель:** [приватный HTTPS](https://plan.tailffc57c.ts.net/sophia/settings/).
На самом PLAN: `http://127.0.0.1:18811/sophia/settings/`; в прежней `/sophia`
добавлена ссылка «Настройки». Загруженный runtime — **`d3a150779da3ad2890079d3c7e42b16400f5aab8`**.
Эта версия опубликована в `feat/sophia-admin-live-20261120` и ветке действующей
интеграции `feat/host-integrator-sophia-unified-20261118`. Master и draft PR14
не объединялись. Последующие изменения только этого паспорта/evidence не
требуют ещё одного перезапуска runtime.

### Фактически подключённые настройки

Панель из 10 разделов и 24 семейств умений теперь читает существующий профиль
физической Spotpear. Работают поиск и подтверждение домашнего города,
проверка Open-Meteo, версионное сохранение, включение/выключение погоды,
история изменений и существующие команды mode/mute/stop. Демо-города,
демо-расходы и локальное сохранение конфигурации исключены. Неподключённые
настройки явно остаются только для ознакомления; Weather.com/OpenWeather,
постоянные единицы, громкость/яркость и новые сервисы не объявлены готовыми.
[Действующий контракт и инструкция](sophia-admin-settings.md).

Удалённый доступ проверяет owner identity существующего Tailscale Serve.
Локальный интерфейс доверяет оператору PLAN. Гостевой cookie разговора
не даёт прав менять профиль колонки. Проверены отказы `403` для отсутствующей/
чужой Tailscale identity и другого Origin, `422` для подмены устройства,
провайдера и координат. Ключи, координаты, аккаунты и домашние реплики не
выдаются этим UI и не внесены в публичные свидетельства.

### Результаты на рабочем компьютере

- **710 PASS локально** и **710 PASS на Windows PLAN** на точном source SHA.
- В изолированном Chrome проверены реальный DOM, поиск/проверка/сохранение
  города на fixture, повторное включение с проверкой, CAS-конфликт, потеря
  HTTP-ответа без второй записи, отказ источника, устаревшая связь и восстановление.
- На живом HTTPS проверены все 10 разделов и 24 строки, desktop 1365 px,
  mobile 390/320 px, отсутствие горизонтального переполнения. Ошибок JS/HTTP,
  микрофонных запросов и голосовых WebSocket от страницы **0**.
- Настоящие local/HTTPS snapshot совпали; TLS проверялся штатно. На рабочем
  профиле validate/apply того же значения вернули `unchanged=true`; профиль,
  история и все 23 базы учёта остались неизменными.
- В **15:26 BRT** один явный запрос проверки существующего погодного источника
  вернул проверенные данные Open-Meteo за **800 мс**, возраст данных **661 с**.
  Домашнее место не менялось. Платных модельных запросов исполнителя **0**.
- Ревизия домашнего контекста совпала с точным ACK действующего provider-сеанса.
  Это подтверждение серверной подсказки; голосовой погодный ответ этим не доказан.

После загрузки колонки: **ready / fast / available**, marin, разрешение
на разговор действует без срока окончания, expert не активен, выбран
Antigravity `ARGON_DEEP / gemini-4-argon-medium / medium`. Получено нативное
подтверждение доступности (`native_framebuffer_unchanged`, render revision 3),
не фотография LCD. Учёт сохранился: **4 fast operations / 14 responses /
14 usage rows**, expert 0. Все шесть существующих служб работают. Повторный
запуск штатного startup launcher дал `existing_stack_untouched`, changed=false.

### Сохранность и откат

До остановки проверены идентичность процессов, отсутствие активного разговора
и точная основа. WIP ROOT/HOST-A/исходного wake worktree сохранён бинарными
patch и побайтовыми копиями. Сохранены **72 policy/proposal/activation файла,
23 usage DB, 1 profile DB и 2 существующих конфигурации**. SQLite backup API,
integrity check и восстановленные копии прошли проверку. Точный возврат
исходников на `6c1cbe7` и повторное применение `d3a1507` проверены в отдельном
CHECK. Производственный откат не потребовался; старые БД поверх данных
пользователя не восстанавливались.

Первый native test launcher выявил старое неявное чтение UTF-8 под cp1252;
исправлен режим запуска проверок, код теста/политика не ослаблялись. Первый
backup preflight остановился до изменения служб из-за удаления проверочной
SQLite-копии с ещё открытым Windows handle; восстановленные копии сохранены
в checkpoint, следующий preflight прошёл. Оба события предшествовали
остановке действующей Софии. Полные приватные backup и receipt остаются на PLAN.

Прошивка **0.4.18-dev-sophia-barge-v4**, NVS и реакция wake Sophia V4 не
менялись. Tailscale Serve и firewall не перенастраивались. Постоянный терминал
не получил новых окон или лимитов. Исправление обращения «София» ограничено
read-only погодой; мутационные голосовые права не расширялись.

Проверка прошла для этой админки и её API. Новый человеческий разговор о погоде,
полная цепочка эксперт→marin→уточнение, измерения акустического wake/audio и
DMA underrun этим прогоном не подтверждены. Они сохраняются отдельными
пунктами сквозной голосовой приёмки.
[Безопасное свидетельство и хеши приватных отчётов](evidence/sophia-admin-live-20261120.json).

## HOST-INTEGRATOR — рабочая админка: исходники готовы, native gate и установка ожидаются, 20 ноября 15:10 BRT

Владелец принял UI и поручил развернуть его на PLAN с доступом через
существующий Tailscale. Основой служит актуальная интеграция: PLAN HEAD
`6c1cbe7`, загруженный runtime `66fcae0`, затем UI-commit `18e66af`.
Это продолжение действующей системы, не замена её веткой документации.
На начальной проверке PLAN online, Tailscale `1.104.5`, частный Serve
`plan.tailffc57c.ts.net:443 → 127.0.0.1:18811`; конфигурация не менялась.
ROOT 2 и HOST-A 64 незакоммиченных файла совпали с прежними fingerprints.

Подготовлена [рабочая панель](../services/phone/dist/admin/index.html),
[owner API](../services/brain/gobot/sophia_admin.py),
[граница доступа](../services/brain/gobot/sophia_admin_access.py) и
[инструкция](sophia-admin-settings.md). Предусмотрены реальные чтение профиля,
поиск/выбор/проверка города, CAS/идемпотентное сохранение, история, существующие
mode/mute/stop и живой безопасный статус. Демо-значения и localStorage
конфигурации исключены; неподключённые настройки остаются явно недоступными.

Исправлен read-only разбор погоды с обращением «София» без расширения
мутационных команд. Добавлено обновление домашней подсказки DirectSession
в idle с точным ACK, отдельно от факта сохранения профиля. Голос, wake,
прошивка, расходы/допуски и пользовательские данные не изменяются этим кодом.

На этом checkpoint исходники ещё **не объявлены установленными**.
Локальные новые API/access/weather/voice tests проходят; итоговый общий
набор, native Windows gate, точный source rollback/reapply, браузерные
сценарии и живые local/Tailscale проверки выполняются следующим этапом.
Факты установки будут добавлены отдельной записью после их наблюдения.

## HOST-INTEGRATOR — UI центра настроек и диагностика погоды, 20 ноября 14:09 BRT

По последнему поручению владельца сначала проработан **UI центра настроек**.
Создан отдельный интерактивный прототип из 10 разделов и 24 семейств умений:
[закрытый макет](https://gobot-sophia-settings.proud-mouse-8733.chatgpt.site/),
[исходники и сценарии](../design/admin-ui/README.md),
[дизайн-контракт](design/sophia-admin-ui-20261120.md),
[проверки](../design/admin-ui/qa.json).
Он опубликован owner-only отдельной Sites-версией `48a888c90d7ad46d90d6db07f6e217bde33721f0`;
публикация succeeded. В проверочном браузере production URL показывает
вход ChatGPT; сам UI проверен на локальной копии тех же SHA файлов.
Это **не установленная рабочая админка**: изменения сохраняются только
в макете браузера, сетевых команд к PLAN, ключей и микрофона в нём нет.

В таблице видны состояние, сервис, режим и настройки; предусмотрены поиск,
категории, боковая панель, сравнение изменений, локальное сохранение,
история и возврат прежних значений. Дом/погода, голос/эксперт, PLAN/службы,
устройства, память, диагностика и расходы разделены по смыслу. «Настроено»,
«есть в системе», «нужна проверка» и «не подключено» не взаимозаменяемы.
Применение на сервере и подтверждение на колонке — отдельные стадии будущего
API; неподдержанные поля обозначены «Проект настройки». Другие погодные
провайдеры не изображены работающей альтернативой Open-Meteo.

### Фактическая проверка погоды и текущего терминала

Read-only проверка PLAN **13:44:21 BRT**: runtime `66fcae0`, физическая
колонка ready / fast / available, marin, Antigravity ARGON_DEEP;
истечение срока отсутствует. Счётчики выросли от пользовательского теста
до **4 fast operations / 14 responses / 14 usage rows**, expert/STT/диктор 0.
Ровно один соответствующий Spotpear-профиль: weather.enabled=true,
provider=open_meteo, место названо, координаты присутствуют и корректны.
Город/координаты, ключи и текст домашнего разговора в артефакты не перенесены.

В **13:45:42 BRT** ровно один вызов существующего WeatherClient.current()
с PLAN успешно получил проверенный ответ Open-Meteo: **887 мс**, возраст
данных **42 с**, часовой пояс присутствует. Конфигурация не изменялась;
платных модельных вызовов исполнителя **0**. Это проверка источника, не
измерение wake-to-audio и не доказательство правильного голосового ответа.

Бесплатно воспроизведён дефект нормализации: `quick_intents.normalize`
снимает «ГоБот», но не «София»; `weather_query` принимает «Какая погода
завтра?» и старое обращение, но возвращает None для трёх проверенных форм
с «София». [Точные результаты](../design/admin-ui/weather-command-reproduction.json).
Погодный tool уже есть в текущем DirectSession; отсутствие адаптера в fast
не является причиной. Причина именно последнего пользовательского отказа
ещё не доказана: нынешний content-free журнал не сохраняет безопасные
поля конкретной погодной операции и результата источника.

### Проверка UI и границы этапа

В Chrome проверены поиск, погодная карточка и вкладки, выбор/подтверждение
примера города, изменение единиц, before/after, сохранение после reload,
история/возврат, все разделы. Адаптивная компоновка проверена в viewport
iframe 390 и 320 px; на 320 px document/client scroll width совпали.
Проверены inert скрытого меню, запрет фокуса на фоне, Shift+Tab/Escape и
закрытие меню при выборе текущей страницы. Исправлены найденные UX-проблемы.
Это браузерный responsive-прогон, не приёмка на физическом iPhone и не
сертификация доступности.

Исполняемые backend/frontend текущего терминала, app **0.4.18**,
политики расходов, профили, ledgers и незакоммиченная работа PLAN/HOST-A
на этом шаге не изменялись. Постоянный терминал не получил окон/лимитов.
Работа UI изолирована в `feat/sophia-admin-ui-20261120` от развёрнутой
интеграционной ветки; PR #14 не изменён и не слит.
Следующий этап: исправление/приёмка погодной команды, безопасная диагностика
результата инструмента, затем owner-bound config API на существующем frontend
с версиями и отдельным подтверждением фактического применения на колонке.

## HOST-INTEGRATOR — 0.4.18 установлена, автозапуск и связь проверены, 20 ноября 12:18 BRT

**Развёртывание выполнено на существующем PLAN и физической Spotpear.**
Загруженный исполняемый runtime —
`66fcae045c74d19a6054de5fa9a02c05e0e0ff09`; последующая фиксация статуса
меняет только этот документ и JOINT_TEST, без перезапуска кода.
Основная интеграционная ветка сохранена; PR #14 остаётся OPEN/DRAFT,
master не изменяется. Frontend HOST-A на 18811 обслуживает актуальный
`services/phone/dist/sophia.js`, SHA256
`04b1a9cd8d35f2e6752f56a73cbbfbb88893f520157c1a4cb2d1b0d7c3c860c6`.

Физический app — **0.4.18-dev-sophia-barge-v4**, 3 695 936 bytes, SHA256
`ada6406195fdd3b481a7537b192cb194e4056fbb6998630b31e0405a21247f3c`.
ROM проверил точную запись; partition/OTA metadata не менялись, NVS не
читался и не записывался. В 12:14:19 BRT получено production **ready / fast /
unmuted / capture connected / available**, generation_allowed=true,
native admission revision 1, expired notice отсутствует. Эксперт по прежнему
опыту проекта — Antigravity `ARGON_DEEP` / `gemini-4-argon-medium` / medium.
Это подтверждение выбора и доступности, не результат платного expert turn.

### Установленные исправления и проверка

- Обычный wake сохранён из установленной V4: тот же WN10 Sophia / DET_MODE95,
  idle pre-AFE PCM, усиление и единственный reader. AEC включается для wake
  во время воспроизведения, с аппаратным reference ES8311.
- Wake и короткое касание во время ответа теперь используют общую процедуру
  отмены: локальная остановка, software/DMA quiet и точный Stop ACK до нового
  ввода. Удержание завершает обмен. Старые ответы и ACK не получают новый
  захват; новый вопрос сохраняется от подтверждённой quiet boundary.
- Одиночная активация использует существующий final-ASR gate. На одном имени,
  пустой/неопределённой короткой активации ответ не создаётся; ожидается вопрос.
  Для слитного имени с вопросом отдельная дополнительная пауза не добавлена
  по коду и тестам. Реальное измерение на голосе владельца ещё требуется.
- Wake во время временного provider reconnect теперь возвращает управляемый
  отказ без закрытия исправного Gateway↔Brain/LAN-соединения. Восстановление
  очищает только соответствующую временную ошибку; вопрос не повторяется
  автоматически.
- Локальный общий gate: **545 PASS / 1 platform skip**, 39 файлов.
  Native Windows gate того же source: **542 PASS / 4 platform skips**, 106.01 s.
  Offline isolation и Antigravity `/permissions` audit пройдены без model turn.

Cloud-free hardware fixture на **новом app** прошёл все семь шагов: whole /
segment DMA finish, AEC/reference, guard перед новым захватом, cancel DMA,
mute и unmute с новым capture epoch. Два authenticated соединения / два
epochs, ошибок 0. AEC действительно обработал **23 новых кадра**, из них
**21 с reference**; максимум **25 212 us < 32 000 us** на кадр, минимальный
наблюдённый запас input stack **1296 bytes** при требовании >=512.
После reconnect AEC ready=true, interrupt_pending=false.

Отдельно проверены queue samples именно синтетического 0.6 s тона:
11 пакетов, max send gap 170.233 ms. Два empty/idle-writer samples относятся
к первому и последнему consumed packet; промежуточные samples (3/5/7/9)
имели output_pending=1 и активный writer. На baseline 0.4.17 также два
краевых empty samples, промежуточная очередь 2 и max gap 107.349 ms.
Encode drops в обоих аппаратных прогонах 0. Это не измерение DMA underruns
и не доказательство плавности реальной речи; живой report остаётся отдельным.

Сначала была корректно отменена установка после слишком короткой 50 s
fixture, не получившей accepted connection до native retry 60 s. Точный
откат 0.4.18→0.4.17 **реально выполнен и проверен**; затем baseline 180 s
на 0.4.17 прошёл. Финальная отдельная попытка допустима только по этой
проверенной истории. Исходные marker/receipt сохранены, неизвестные записи
не повторялись. Финальная квитанция:

`wake-barge-firmware-deployment-66fcae045c74-retry-after-verified-rollback.json`
SHA256 `f717587b12208f721a7d44ba9ec98b72dbdc5948d1a50a05d3a74d94aa91b318`.
Полный AEC fixture report SHA256
`3fd7e4ad66f5ec39ba02028af1dcf35db11ab51fd2273c9295dc4a7130db89c9`.

### Постоянный терминал и автозапуск

Установлен один per-user Startup **GoBot Sophia.lnk**. Он запускает
существующий `tools/sophia_terminal_startup.py start --execute` через
проектный pythonw при входе **PLAN** в Windows. Native COM private candidate
и установленный ярлык прочитаны обратно; до/после launcher подтвердил
NOOP с теми же PID/create-time и protected hashes. Это проверка установки
и идемпотентности; принудительная перезагрузка Windows не выполнялась.
До входа в учётную запись автозапуск не заявляется (DPAPI/CLI current-user).
Другие Startup items, службы Windows, scheduled tasks и ExecutionPolicy
не менялись. Откат — удалить только этот созданный ярлык при совпадении SHA
из приватной квитанции `startup-install-86594a50ee7f452dab4de33a3e011e2c/result.json`.
SHA256 квитанции:
`81375b0f068ea99feb1a86b894ed964d1fa841963ed6d77ea662dd1b30a8664c`;
созданного и повторно проверенного ярлыка:
`0ec96cd03e336a860c0aedc4c901f2d7069b3b66b967e29db733d04d03897fc8`.

Постоянный `sophia_owner_terminal` остаётся включённым: expiry, проектные
денежные/общие количественные ограничения отсутствуют. 180 s fixture и
150 s диагностического наблюдения **не являются окнами доступности**.
Сохранены 72 policy/proposal/activation файла, 21 исторический ledger,
два действующих ledgers, профиль, ключи, конфигурации и WIP трёх worktrees.
Учёт после работ: **3 fast operations / 9 responses / 9 usage rows**,
expert/STT/диктор 0; новые model requests исполнителя — **0**.

Read-only наблюдение **150.008 s PASS**: +30 application keepalives,
+30 device control messages, +2502 входных пакета; за прогретую часть
+2333 encoded frames / +14 000 input blocks. Channel timeouts и fault/reset
markers — 0; ошибок, перезапуска Gateway и новых encode drops не было.
Максимальный возраст control receipt 5.015 s. Native admission подтверждён
28 USB-записями за 135.699 s, revision 1; app 0.4.18 / Wi-Fi / enrollment /
unmuted и отсутствие expired notice подтверждены metadata. Это framebuffer
receipt, не фотография экрана и не измерение акустики. Owner activity не
наблюдалась; scope и учёт неизменны. Наблюдатель завершён, COM3 освобождён;
сам терминал остаётся доступен. Приватная квитанция:
`wake-barge-idle-observation-1795187722688431400.json`.

### Оставшаяся живая приёмка

Аппаратная fixture не является проверкой человеческого wake/touch или
качества речи. В новом app пока нет живых barge wake/tap событий владельца.
Не заявляются успешная акустическая проверка, реальная задержка первой
контрольной реплики или полный fast→marin→Antigravity→marin→follow-up.
Первая фраза в любое удобное время: **«София, сколько будет два плюс три?»**.
Её report должен отдельно показать wake→endpoint→first audio→device playback
и heard-context после playback_finished. DMA underrun counter пока не
инструментирован; sampled playback queue/gap и provider completion нельзя
подменять заявлением «underruns=0».

## HOST-INTEGRATOR — baseline с корректным ожиданием пройден, 20 ноября 12:07 BRT

Cloud-free проверка восстановленной **0.4.17** с длительностью 180 s прошла:
два принятых authenticated соединения, два capture epochs, whole/segment DMA
finish, защита до нового захвата, подтверждённая остановка, mute и новое
подключение после unmute. Ошибок и реальных wake events нет. Получены
24 456 PCM24 samples только внутри fixture; сырой звук и текст не сохранены,
provider calls 0. После восстановления прежней команды Gateway физическая
колонка снова ready / fast / available, revision 3 в 12:07:36 BRT.
Другие процессы, WIP, authority и учёт сохранены.

Приватная итоговая квитанция:
`wake-barge-fixture-reconnect-probe-66fcae045c74.json`, SHA256
`fc94cce7b9dfb5796508b8250d43cb756814e81cf911fed69238c36592c125c2`.
Полный fixture report SHA256:
`18a9bfc498265bbaa4ab75dcc8d5d0c8b4ca34965e4d5b497e28aebb3fe9442a`.

Начата отдельная однократная установка того же точного app 0.4.18 после
известного проверенного отката. Её marker/receipt имеют суффикс
`-retry-after-verified-rollback`; исходные неудачные свидетельства не
переписаны. Требуются исходный receipt `c2ff208…`, baseline `fc94cce…`,
совпадение истории markers, новый ROM preflight и аппаратный AEC fixture
180 s. Итог новой записи и AEC пока не объявляется. Постоянный пользовательский
терминал не получил ограничений; длина fixture относится только к диагностике.

## HOST-INTEGRATOR — сервер установлен, аппаратный откат подтверждён, 20 ноября 11:50 BRT

На PLAN установлен и загружен runtime
**66fcae045c74d19a6054de5fa9a02c05e0e0ff09**. Native Windows gate:
**542 PASS / 4 platform skips**, 39 файлов, 106.01 s; source deployment
подтвердил physical ready / fast / unmuted / capture connected / available.
Незакоммиченная работа трёх worktrees, политики, ключи, пользовательские
профили и учёт сохранены. Постоянный допуск остаётся без expiry и проектных
денежных/количественных ограничений.

App **0.4.18-dev-sophia-barge-v4** действительно записан и проверен ROM:
точный SHA `ada6406195fdd3b481a7537b192cb194e4056fbb6998630b31e0405a21247f3c`,
partition/OTA metadata неизменны, UART подтвердил version 0.4.18,
Wi-Fi/enrolled=1, muted=0, phase=0. Однако следующий cloud-free fixture
за 50 s не получил ни одного **принятого** device connection; аудиосценарий
и AEC не выполнялись. `connections=[]` не исключает отклонённые TLS/auth
попытки и не является доказательством неисправности DSP.

Предусмотренный точный откат на **0.4.17-dev-sophia-ui-v4** выполнен и
проверен ROM/UART; metadata сохранены. В 11:49:57 BRT production снова
подтвердил physical ready / available, revision 1, runtime 66fcae0.
Поэтому **текущая физическая версия пока 0.4.17**, а wake/touch interruption
0.4.18 ещё не принято. Старый marker и failed receipt сохраняются:

`wake-barge-firmware-deployment-66fcae045c74.json`
SHA256 `c2ff208c340e7be5f40380138a1c1b1ce2dc126f79e7939efde928ee8c285b0a`.

Найден конкретный недостаток процедуры: после boot при выключенном Gateway
унаследованный unified auto-probe назначает повторное соединение через
60 s, а fixture слушал только 50 s. Installer требует обычный UART-ready,
не HOST-ready. После rollback обычный Gateway получил physical ready лишь
примерно через 65 s после UART-ready — это согласуется с данным таймингом.
Перед новой записью проверяется существующий cloud-free fixture с 180 s
на уже восстановленной 0.4.17, без ROM/app/USB-команд. Повторная установка
может опираться только на точное свидетельство известного отката и успешный
baseline; неизвестная запись автоматически не повторяется.

Учёт на всём шаге неизменен: **3 fast operations / 9 responses / 9 usage rows**,
expert/STT/диктор 0, model requests исполнителя 0. Startup shortcut пока
не установлен. Нового окна доступности владельцу не вводилось; 50/180 s
выше относятся только к одноразовой аппаратной диагностике.

## HOST-INTEGRATOR — связь восстановлена после перезагрузки PLAN, 20 ноября 11:26 BRT

После сообщения владельца о восстановлении компьютера PLAN снова доступен
(Desktop Commander 0.3.4). Проверка выявила отсутствие **всех шести**
проектных listeners 18781–18784, 18789 и 18811. Последняя загрузка Windows —
19 ноября около 21:50 BRT. Старого gate/pytest нет, отчёт его завершения не
создан; прежних попыток записи нового app нет. Это подтверждённая причина
текущей недоступности разговорного сервера, отдельно от прежних wake-дефектов.
В действующем RUNBOOK OS autostart не предусмотрен: ручные службы после
перезагрузки сами не поднялись.

Запущены только сохранённые команды: существующий supervisor/4 workers,
Gateway и прежний frontend HOST-A. Исходники при восстановлении не менялись.
Загруженный runtime теперь **e229eee331d5e503be4b40908777ac4fc52dca1f** —
документальный потомок прежнего 61b7d8e с тем же исполняемым кодом.
Физическая колонка подтвердила **ready / fast / capture connected**,
генерация разрешена, native admission **available**, revision 11,
expired notice отсутствует. Ввод/эксперт не активны. Плата пока на прежнем
app 0.4.17; новый 0.4.18 ещё не записан.

Сохранность WIP, ключей, 72 policy/proposal/activation файлов, 21 исторического
ledger и двух текущих ledgers подтверждена; профиль/конфигурации сохранены.
Учёт до/после восстановления совпадает: **3 fast operations / 9 responses /
9 usage rows**, expert/STT/диктор — 0. Grant/mount changes, firmware writes
и model requests исполнителя — 0. Приватное свидетельство PLAN:

`resume-after-boot-1795184720188580700/result.json`.

Продолжается подготовка постоянного **однократного запуска после входа PLAN
в Windows**, без нового daemon/service и без изменения разрешений: использовать
существующие точные команды, не перезапускать живые owned processes, не
затрагивать чужие listeners. Работа до входа в учётную запись не заявляется,
поскольку существующие DPAPI/CLI-доступы привязаны к текущему пользователю.

Дополнительно локально воспроизведён независимый дефект: валидный wake во
время provider reconnect вызывал исключение `cloud_not_ready` и закрывал
живой Gateway↔Brain/LAN-сеанс. Подготовлен точечный отказ `transport_unavailable`
без закрытия соединения, резервов, PCM или повторения вопроса; новый явный
wake после восстановления проходит обычный admission. Это отдельная
регрессия, не подмена подтверждённого диагноза отсутствовавших служб.
Изменения wake/barge, runtime recovery и автозапуска проходят новый общий
gate перед согласованной установкой. Постоянный допуск остаётся активным.
Локальный gate нового набора: **545 PASS / 1 platform skip**, 39 test files,
21.67 s. Новый launcher дополнительно прочитал настоящие Windows PID/cmdline/
manifest и подтвердил шесть работающих служб без изменения процессов.
Это read-only проверка; сам Startup shortcut ещё не установлен.

## HOST-INTEGRATOR — повторное «связь потеряна», PLAN остаётся Offline, 20 ноября 11:05 BRT

Владелец сообщил, что сразу после wake колонка показывает потерю связи.
Свежая проверка Desktop Commander: **PLAN Offline, last seen около 13 часов**.
Отдельный безопасный запрос времени на PLAN отклонён инструментом именно
потому, что устройство offline; команда не выполнена. Удалённых перезапусков,
записи app, платных обращений или изменения постоянного допуска в этом ходе нет.

Точная причина сегодняшнего сообщения **не установлена**: недоступность
Desktop Commander не доказывает выключенный компьютер или сбой Wi-Fi
колонки. Нужен свежий PLAN/USB snapshot. Код установленной 0.4.17 различает
локальный `HOST: связь потеряна` (`HostFault(reason)`) и полученный по LAN
серверный `state=error` (`Связь недоступна`). После HostFault локальный wake
может продолжать распознаваться при неподключённом сервере. При восстановлении
доступа проверить точный `GOBOT_HOST_RC1_FAULT reason`, Wi-Fi, listener/PID
Gateway 18789, Brain 18781 и provider lifecycle, учитывая возраст status-файла.

Возможный отдельный путь по коду: wake при `DirectSession.ready=false`
получает `cloud_not_ready`, после чего WS API может закрыть внутреннюю
Gateway↔Brain сессию и тем самым физический HOST-сеанс. Это гипотеза для
проверки по свежим логам, **не доказанный диагноз** данного обращения.
Hello `host_stream.firmware` сохранил литерал 0.4.16 и не различает 0.4.17/18;
версию подтверждать через native UART/boot и точный app SHA.

Подготовленный код 00e40da/0.4.18 остаётся **не развёрнутым**. После
восстановления PLAN сначала установить судьбу прежнего gate PID19328 и его
pytest child; новый gate не запускать параллельно в том же worktree/ref.
Дальнейший gate/receipt должен соответствовать фактическому новому target,
а не переименованному отчёту d8ae049. Если после перезапуска PLAN загрузился
документальный e229eee вместо 61b7d8e, сначала проверить совпадение исполняемых
исходников и адаптировать только фактическую исходную runtime provenance.
Постоянное разрешение владельца остаётся в силе; дополнительные окна/лимиты
не вводились. Конкретное внешнее действие прежнее: включённый PLAN с сетью
и работающее подключение Desktop Commander.

## HOST-INTEGRATOR — исправления готовы, установка остановлена потерей доступа PLAN, 19 ноября 21:55 BRT

**Текущий блокер — удалённый доступ к PLAN.** После запуска изолированного
Windows gate PLAN перестал отвечать на команды Desktop Commander.
`read_process_output` завершился MCP timeout; независимое чтение сохранённого
отчёта получило `Timeout - no response from device` в 21:52:50 BRT.
Реестр ещё показывал Online, но с устаревшим last-seen; это не доказательство
доступного хоста. Причина (сон, сеть или агент доступа) пока не установлена.
Повторная проверка в **22:04 BRT** уже показала PLAN **Offline**, last seen
20 минут назад. Это подтверждает текущую недоступность удалённого доступа.

Последнее подтверждённое рабочее состояние: PLAN runtime `61b7d8e`, main
source HEAD `e229eee`, Spotpear `0.4.17-dev-sophia-ui-v4`. Новый source
`d8ae049870d674aa3c83fbab769f0ffded1fe2a9` реализует standalone-wake gate и
согласованное wake/touch interruption; код и готовый firmware manifest
сохранены в интеграционной ветке. **Развёртывание исходников, остановка
рабочих служб и запись app не запускались.** Поэтому новую функцию нельзя
считать установленной или принятой владельцем.

Готово: локальный gate **507 PASS, 1 platform skip / 37 файлов**, сборка
`0.4.18-dev-sophia-barge-v4` и её побайтовое восстановление на PLAN из
сохранённого 0.4.17. Native Windows gate запущен в существующем изолированном
worktree, PID `19328`; итоговый отчёт пока недоступен, PASS не заявляется.
Аппаратный AEC/DMA fixture, idle observer и живое wake/touch не выполнялись.
Provider/model calls исполнителя, grant/mount changes и firmware writes — **0**.
Постоянное разрешение владельца и прежние политики/учёт не изменялись.

Конкретное внешнее действие: восстановить подключение **PLAN в Desktop
Commander**, оставив компьютер включённым; если приложение работает, но
удалённые команды не проходят — перезапустить само приложение доступа.
Новое разрешение на расходы/окно/прошивку не требуется.

После восстановления сначала проверить PID/итог gate, текущие refs/runtime,
отсутствие активной реплики и неизменность HOST-A/main WIP. Не повторять
неизвестную операцию автоматически. Сверить возможный завершившийся push
из старого gate с новым docs HEAD; затем применить тот же проверенный код,
строгую app-only пару 0.4.17↔0.4.18, бесплатный AEC/DMA fixture и наблюдение.
Отдельно проверить причину исчезновения PLAN, включая режим сна, прежде
чем считать постоянно доступный терминал устойчивым. Приватные подготовленные
helpers `host_integrator_wake_barge_{gate,apply,flash,publish_status,observe,usb}.py`
и обе точные app images уже находятся на PLAN; все их записи до потери
связи подтверждены. PR #14 остаётся draft, master не изменять.

## HOST-INTEGRATOR — новый живой тест выявил отдельное слово и отсутствие interruption, 19 ноября

Владелец сообщил: повторное «София» и касание не прерывают ответ;
одиночное wake-слово вызывает ответ до вопроса. Это **не принято** как
корректный разговор. Постоянный терминал остаётся активным; повторное
одобрение времени/денег не требуется. Установленный пока runtime —
`61b7d8e0a44494a1c015eefbe17d4458489d71e0`, source HEAD `e229eee`,
прошивка `0.4.17-dev-sophia-ui-v4`. Следующие исправления готовятся,
но ещё не установлены.

Свежий scoped журнал физической колонки за 21:08 BRT установил:

- Одна activation привела к одному `response.create`, trigger `wake_word`,
  reason `input_final_transcript`. Новый nonce был принят настоящим provider;
  чужих/неопознанных response ACK в этом эпизоде не наблюдалось.
- Отдельная ASR-модель выдала содержательную гипотезу для activation-фрагмента,
  поэтому фильтр только по тексту имени не мог его остановить. Дословный
  домашний текст остаётся в приватном DPAPI-журнале, не в Git.
- Первый `provider_audio_end_ms=1472` включает 450 ms завершающей тишины.
  При штатном 1000-ms pre-roll речевой хвост заканчивается примерно через
  22 ms после позиции локального детектора. Реальный `captured_samples=48840`
  при 24 kHz дополнительно превысил прежний 48000-sample критерий короткого
  wake-фрагмента. Нужна привязка к capture/VAD координатам, а не к догадке ASR
  и времени доставки пакетов.
- Ответ доиграл до physical playback receipt; heard-context записан после
  получения этой квитанции. Follow-up получил пустую/неуспешную транскрипцию
  и закрылся без второго ответа. Этот эпизод не показывает прежнего обрыва 1011,
  но подтверждает отдельный дефект допуска activation-only audio.
- В текущей прошивке KWS запрещён во время output/busy; активное короткое
  касание игнорируется. Gateway также игнорирует wake при output/input cursor.
  Поэтому требуемое wake/tap interruption действительно отсутствовало.

Подготовлено согласованное изменение: координаты начала PCM и callback
детектора проходят до Brain. VAD-граница около callback считается кандидатом
на отдельную активацию, не доказанным концом слова. Сохраняется существующий
двухсекундный final-ASR gate: распознанное имя вместе с вопросом пропускается,
а одиночное имя или неоднозначная короткая гипотеза возвращают ожидание
вопроса без `response.create`. Дополнительного отдельного ожидания для
обычной слитной фразы не добавлено. Если ASR потеряет имя, а весь короткий
вопрос закончится до запоздавшего callback, система ждёт продолжения;
акустическая проверка остаётся необходимой.

Повторный wake/короткое касание немедленно запрещают старый output и очищают
локальные очереди. Новый ввод требует physical software+DMA quiet и
коррелированного Brain Stop ACK; удержание завершает операцию без нового
ввода. Пока сервер подтверждает остановку, новый вопрос сохраняется в
существующем ограниченном RAM ring после физической тишины. Никакого
автоматического повторного платного запроса при ошибке нет.

Собран `0.4.18-dev-sophia-barge-v4`, 3 695 936 bytes, SHA256
`ada6406195fdd3b481a7537b192cb194e4056fbb6998630b31e0405a21247f3c`.
Точный app восстановлен и проверен в приватном каталоге PLAN; **ещё не
прошит**. Idle V4 feed/model/gain/DET_MODE95 сохранены. Только активный
playback KWS получает ESP-SR AEC по аппаратному reference ES8311; input
task stack увеличен до 6144 bytes, без второго микрофонного reader/model.
При allocation failure raw playback KWS не включается, touch/idle остаются.
ASan/UBSan проверяют framing/clock/interrupt helper с DSP stub; реальное
подавление эха ими не подтверждается. Подготовлены точная установка/откат
0.4.17↔0.4.18 и короткий бесплатный аппаратный прогон с тихим тоном:
новые AEC/reference frames, процессорное время и запас input stack.
Локальный согласованный gate: **507 PASS, 1 platform skip**, 37 test files,
25.13 s, без реальных provider calls. Native Windows gate, установка и
аппаратный прогон ещё впереди; этот результат не является живой приёмкой.

Ниже — подтверждённое предыдущее развёртывание и история.

## HOST-INTEGRATOR — завершение разговора и исправление обрывов установлены, 19 ноября 20:54 BRT

**На PLAN установлен runtime `61b7d8e0a44494a1c015eefbe17d4458489d71e0`
в 20:54:10.500 BRT.** Это transport-исправление `96422f8` и тестовая правка
коротких pytest ID; до него в 20:27:45 установлен `1b7046c` с обработкой
реплик/Stop. Физическая колонка подтвердила `ready`, capture connected,
микрофон включён, генерация разрешена; native receipt `available`,
`input_allowed=true`, `notice_rendered=false`, revision 9.

Прошивка остаётся `0.4.17-dev-sophia-ui-v4`, app SHA256
`d9c8cbb390da510dc8b94edf990b558cc23110d3d51bc9f1885311b849b39d0f`.
Предпочтительный V4 wake, модель, feed, gain и DET_MODE95 сохранены.
Эти два обновления не перепрошивали колонку.

Постоянный `sophia_owner_terminal` / `sophia-owner-terminal-20261119`
продолжает работать без даты окончания, общих финансовых, временных,
токенных и количественных ограничений проекта. SHA существующего proposal:
`6eca55a9fb812cfcbae2e6d6eefe0b4e2673c42e9ad7625a404c1e0848c24225`;
owner authorization:
`02fecda67b966be579198fb292ee7d3f6e6c0c7db0dc4e624e1fba444bdd3dfa`.
Grant/mount mutations при последних двух установках — 0. Нового окна
доступности или повторного согласования времени/суммы/SHA не требуется.
Технические таймауты зависшего обмена и возможность отмены сохраняются;
квоты внешнего провайдера проект не меняет.

### Что установлено и как закончить разговор

- Каждый committed device audio item ждёт собственный final ASR до запроса
  генерации; пустой/failed/timeout и точное завершение не создают ответ.
  Используется имеющаяся транскрипция Realtime, исходный audio item сохраняется.
  Ожидание ограничено 2 s; это корректностная проверка, её реальный вклад
  в задержку новой слитной реплики ещё нужно измерить.
- «Стоп», «София, стоп», «Закончим разговор» во время listening/follow-up
  завершают текущий обмен локально, без сгенерированного прощания; следующий
  явный wake доступен. Во время playback голосовой barge-in не реализован.
  [Панель Софии](https://plan.tailffc57c.ts.net/sophia) → «Колонка Spotpear» →
  «Остановить ответ» завершает listening/playback/follow-up/expert.
  «Выключить микрофон» дополнительно оставляет колонку muted.
  Короткое касание активной колонки не Stop.
- Каждое отправленное `response.create` имеет opaque nonce; ACK/текст/audio/tools
  старого запроса после Stop и нового wake не получают прав новой реплики.
  Старый usage учитывается в первоначальной operation. Отклонение старого ACK
  передаёт telemetry, не сбивает новое воспроизведение сообщением error.
  ACK ожидается до 5 s, без автоматического платного повторения.
- Follow-up не отправляет samples раньше максимума прежнего floor,
  полученного capture-end и физического input-task read cursor + 3200 samples.
  Сохраняется 200-мс wall-clock guard. Это граница capture, а не акустическое
  доказательство отсутствия эха или RX DMA clock.
- Brain явно использует имеющийся SansIO transport через
  `BrainWebSocketProtocol`. На установленном Uvicorn 0.49 добавлены public
  pause/resume callbacks, освобождение ожидающей отправки при connection_lost
  и проверка потери соединения до/после writable wait. Зависимости, остальные
  workers, firmware и playback pacing не обновлялись.
- В прежнем явно включённом scoped DPAPI-журнале колонки сохраняются финальные
  ASR-гипотезы и финальные ответы с playback qualifier; raw audio и provider
  payload не сохраняются, retention — 7 дней. Тексты не создают semantic memory.
  Записываются причины и идентификаторы отправленных provider commands.

### Что установлено по старому сбойному эпизоду

Старый runtime `532` создал 7 ответов после 3 wake: группы 1/3/3. Четыре
лишних `response.create` следовали за новыми speech/VAD-фрагментами в
автоматическом follow-up. `create_response=false`: модель не получала права
самостоятельно создавать ответы. Пять final ASR приходили на 379–483 ms
позже уже отправленного `response.create`. Это подтверждает преждевременную
генерацию; старые content-free записи не позволяют восстановить дословные
вопросы/ответы или установить, было ли исходным звуком эхо колонки.

Восьмой ответ на том же старом runtime начался после wake 20:19:22,
first audio 20:19:27; whole playback не подтверждён. В Brain найден traceback:
`websockets.legacy.protocol.transfer_data → read_data_frame → pong →
write_frame → drain → _drain_helper:308 AssertionError`. Время изменения
хвоста Brain.log — 20:19:30; detach следует через 10.022 s, а Gateway получает
close 1011 ещё через 4.755 s. Причина — конфликт paused drain при одновременной
отправке audio/Pong. Ошибка воспроизведена без socket/provider на точно том же
normalized исходнике websockets 16.0. Это подтверждённый серверный обрыв;
Wi-Fi как причина именно этого эпизода не подтверждён.

Опция SansIO документирована в [Uvicorn WebSockets](https://uvicorn.dev/concepts/websockets/)
и [Uvicorn Settings](https://uvicorn.dev/settings/). Для PLAN 0.49 одного
выбора SansIO недостаточно: необходимые callbacks и disconnect guard включены
в установленный проектный класс и проверены настоящими loopback-соединениями.

### Проверки и фактический учёт

| Проверка | Результат |
|---|---|
| Input/Stop/correlation, первая установка | 386 local PASS, 1 Windows-DPAPI skip / 21.51 s; 384 Windows PASS, 3 platform/compiler skips / 77.75 s |
| Полный gate с transport, 32 файла | 393 local PASS, 1 Windows-DPAPI skip / 27.91 s; 391 Windows PASS, 3 platform/compiler skips / 77.78 s |
| Новые transport-сценарии | 7 PASS: auth, PCM bounds, Stop/Ping, Pong при paused audio, точное resume, clean close и abort |
| Исправление переносимости pytest | Только короткие parameter IDs; 7 local PASS / 1.63 s, затем полный Windows gate PASS |
| Provider/model calls тестов и deployer | 0 |

Первый Windows запуск второго пакета остановился до тела oversized PCM-теста:
автоматический pytest ID превысил предел переменной окружения Windows. Это
исправлено без изменения payload, assertions или production-кода. Неуспешный
кандидат `96422f8` отдельно не развёртывался; установлен прошедший gate `61b7d8e`.
Платформенные пропуски покрыты другой платформой; настоящий DPAPI проверен на PLAN.

Обе установки сохранили 72 policy/proposal/activation файла, 23 ledger,
профильную БД, две конфигурации и WIP трёх деревьев. Backup согласован с
SQLite WAL; исторические ledger логически неизменны, текущим разрешено только
добавление учёта/settlement. Source-only откат второго пакета подготовлен к
`1b7046c` с сохранением постоянного mount и накопленного учёта; при успешной
установке он не выполнялся. Сохранённый ранее физический rollback описан ниже.

Перед вторым обновлением и после него: **2 fast operation, 8 response attempts,
8 usage rows**. Восьми ответам соответствует прежняя оценка $0.05615752 без
неподтверждённой стоимости входной транскрипции. Эксперт/STT/TTS/cue attempts — 0.
Вторая operation была допущена ещё на `1b7046c` в 20:49:21.807 BRT после
активации устройства. За 8 s не поступило detected speech/endpoint/ASR;
в 20:49:30.031 обмен завершился по `silence` с возвратом ready. Ответов и
usage у этой operation — 0. По журналу нельзя отличить намеренный wake
от ложного wake/касания. Stage2 deployer её не создавал: до/после установки
счётчики идентичны. В snapshot нового runtime в 20:54:47 BRT есть только ready,
telemetry и admission_status; новых provider requests и final-text событий нет.
Реальный provider echo nonce новым обращением владельца ещё не подтверждён.

Первое idle-наблюдение после `1b7046c` прошло: 150.020 s, 30 keepalive,
31 control message, 2502 capture packets, max control age 5.009 s;
28 USB-подтверждений available за 135.667 s.

**Повторный физический idle-прогон на `61b7d8e` — PASS:** 150.002 s,
30 keepalive, 30 control messages, 2502 capture packets; max control age
4.952 s, без channel timeout, fault/restart и ошибок. Native available
подтверждён 28 USB-записями за 135.750 s, revision 9. Owner activity не
наблюдалась; scope и usage остались прежними. COM3 освобождён.
Окончание этого read-only observer не выключает терминал.

### Следующая физическая проверка

**Приёмка ещё не завершена:** новый разговор на физической колонке,
проверка самоответов после паузы, реального provider correlation, плавности и
полная цепочка с Antigravity/ARGON_DEEP → marin → уточнение остаются pending.
Ни unit-тесты, ни idle receipts не являются подтверждением качества звука.
Эксперт выбран из установленного Antigravity: `ARGON_DEEP`,
`gemini-4-argon-medium`, effort `medium`; новые реальные expert calls не делались.

Владелец может проверять в удобное время; журнал работает независимо от
присутствия исполнителя. Начальная фраза: **«София, сколько будет два плюс три?»**,
затем около 10 s тишины. Дальше отдельное «София» с паузой и вопросом;
затем аналитический вопрос эксперту без обязательного свежего веб-поиска.
Для следующего живого ответа нужны новые метрики wake → endpoint_decided →
first_audio_packet → playback_started, буфер/underrun и commit контекста после
`playback_finished`. Старые измерения ниже нельзя выдавать за новые.
Событие старта драйвера не является акустическим измерением; прямой DMA
underrun counter не инструментирован, доступны отдельные software queue
и packet-gap показатели. Их нельзя обозначать как доказанные DMA underruns.

Приватные свидетельства второго пакета:
`stream-recovery-windows-tests-61b7d8e0a444.json`,
`stream-recovery-source-deployment-61b7d8e0a444.json`,
`stream-recovery-source-1795132370347288700/result.json`,
`stream-recovery-readiness-1795132487890519900.json`,
`stream-recovery-idle-observation-1795132490883472300.json`.
Первый пакет: `turn-recovery-windows-tests-1b7046ccca0f.json`,
`turn-recovery-source-deployment-1b7046ccca0f.json`,
`turn-recovery-idle-observation-1795130906709804700.json`.

Ниже — история предыдущих этапов. Старые ожидания нового расходного окна
заменены постоянным OWNER_DIRECT и не являются текущим блокером.

## HOST-INTEGRATOR — постоянный режим включён; расследуется самопродолжение, 19 ноября 19:55 BRT

**Постоянный допуск реально установлен в 19:42 BRT.** PLAN загружает
`5322028d1e417139390a5ade29d4e06ecb5c84ca`, колонка — прежнюю
`0.4.17-dev-sophia-ui-v4`. Новый профиль `sophia_owner_terminal`, epoch
`sophia-owner-terminal-20261119`, не имеет срока окончания и общих денежных,
временных, токенных или количественных квот. Точный proposal SHA256:
`6eca55a9fb812cfcbae2e6d6eefe0b4e2673c42e9ad7625a404c1e0848c24225`;
owner-authorization SHA256:
`02fecda67b966be579198fb292ee7d3f6e6c0c7db0dc4e624e1fba444bdd3dfa`.
Дословное новое OWNER_DIRECT сохранено в приватной immutable записи.
Отключённое finite-предложение `sophia-joint-ready-20261119` не активировалось.

Native receipt подтверждает `available`, `input_allowed=true`,
`notice_rendered=false`; capture подключён, fast/unmuted, генерация разрешена.
Сохранены WIP трёх деревьев, все прежние 67 policy/proposal/activation файлов,
21 исторический usage ledger, профильная БД и две конфигурации. Добавлен
отдельный учёт постоянного режима; старые расходы и сроки не сбрасывались.
Сервисное обновление не меняло firmware/NVS или предпочтительный V4 wake.
Source/mount rollback подготовлен из сохранённых байтов; он не выполнялся,
поскольку установка прошла. Journal opt-in этой колонки и retention 7 дней
сохранены; retention журнала не ограничивает время пользования терминалом.

Локальный gate: 310 passed / 19.14 s. Финальный Windows gate:
**307 passed, 3 platform skips / 60.31 s**; все пропущенные проверки прошли
локально. Первая Windows попытка выявила гонку в старом тесте: фиксированных
250 мс не хватало на 200-мс guard плюс реальные async policy/SQLite операции.
Тест теперь ждёт саму guard-задачу с таймаутом 3 с; производственная задержка
этим изменением не менялась. Provider calls в gate — 0; native isolation audit
использовал mock Codex и Antigravity `/permissions` без model turns.

### Новый фактический дефект после включения

Владелец сообщил: после ответа София начала разговаривать сама с собой,
в частности произнесла «что у тебя на уме?», и попросил исправить завершение
разговора и выяснить отправляемые в Realtime запросы. Ретроспективное чтение
DPAPI-журнала exact board/source `532` дало 1019 content-free событий:
**3 wake, 7 `response.create`**; распределение ответов по wake — **1 / 3 / 3**.
Четыре дополнительных ответа следовали после нового VAD-фрагмента в
автоматическом followup. Это не доказательство того, какой именно звук
попал в микрофон: старый журнал не сохранял PCM или тексты.

В пяти обычных фрагментах Brain отправил `response.create` до получения
окончательной входной транскрипции; она пришла через 379–483 мс
после запроса. Provider VAD `create_response=false`; генерацию запросил Brain.
Независимо воспроизведены на synthetic transports: ответ на пустой ASR,
необработанное `stop_output` для «стоп», нераспознанный префикс «София»,
поздний `response.create` после завершившегося Stop при задержанной резервации.
В Gateway отдельно воспроизведён нулевой capture-domain guard при задержанном
uplink после playback receipt, несмотря на 200 мс ожидания по часам PLAN.
Дополнительный независимый synthetic repro подтвердил: поздний
`response.created` уже отправленного старого запроса после Stop и нового wake
мог привязаться к новому turn. Это отдельный возможный механизм ответа на
предыдущий вопрос; ретроспективный журнал не доказывает его в конкретном
эпизоде владельца. Исправляется opaque per-request metadata correlation,
адресная отмена старого response и раздельный учёт его фактического usage.

Однократный управляющий Stop принят; он не отключал постоянный допуск.
Свежий read-only статус снова подтверждает физический ready/available.
Учёт на этой точке: 1 fast operation, 7 responses, 7 измеренных usage rows,
0 unknown response rows, оценка ответов **$0.04129968**. Входная транскрипция
тарифицируется отдельно, её итоговая сумма этим числом не подтверждена.
Экспертных заданий и отдельных STT/TTS attempts в новом scope — 0.

### Первая фактическая цепочка времени и буфера

Все интервалы ниже относятся к одному PLAN monotonic clock. Это первый
зафиксированный ответ, а не подтверждение дословного распознавания контрольной
фразы. Начало воспроизведения — receipt от драйвера, не внешний акустический замер.

| Точка | От получения wake |
| --- | --- |
| endpoint_decided | 653 мс |
| first_audio_packet | 1951 мс |
| driver-submit playback receipt | 2019 мс |

Endpoint → первый пакет: 1298 мс; первый пакет → playback proxy: 68.5 мс.
Проверка короткого wake-фрагмента в этом заходе занимала около 462 мс до
`response.create`; нулевую добавочную задержку для обычной слитной фразы
объявлять нельзя. Первый playback summary: 195 пакетов, 98 progress receipts,
максимальный send gap 569.7 мс, 9 наблюдений пустой software queue, из них
7 одновременно с idle writer, encode_drops delta 0. DMA underrun:
**not_instrumented**. Heard-context commit произошёл на 4.58 мс позже
физического whole-playback receipt. Четыре других завершённых ответа также
зафиксированы только после соответствующих receipt; прерванные ответы
нельзя считать полностью услышанными.

150-секундный idle observer завершил только собственное наблюдение после
нового обращения владельца, без вмешательства в разговор; полные 150 с
в этом прогоне не состоялись. COM3 закрыт. Постоянный допуск продолжает действовать.

**Текущая работа:** исправление допуска пустого/управляющего аудиофрагмента,
голосового Stop без закрытия терминала, защиты от позднего запроса после Stop,
и capture-domain guard. Для дальнейшей диагностики добавляются финальные
ASR/answer-тексты только в существующий scoped DPAPI-журнал по явному поручению
владельца; raw audio, инструкции/секреты и личная память не записываются.
Исправления реализованы локально: каждый device audio commit ждёт свой final
ASR (до 2 с, без нового STT-вызова), пустой/ошибочный результат и точная команда
завершения не резервируют и не запрашивают ответ; Stop оставляет транспорт
готовым к новому wake. Проверки эпохи/turn после async admission/reservation и
под send lock запрещают поздний `response.create`. Followup начинает передачу
не ранее physical capture floor + 3200 samples (200 мс при 16 кГц), сохраняя
имеющийся 200-мс wall-clock guard и начальный V4 wake/pre-roll. Этот sample
floor относится к прочитанному capture input, не к доказанному RX DMA head;
акустическое подавление эха этим измерением не подтверждено.

Связанный local gate: 421 passed / 14.90 s; финальные 54 input-проверки —
54 passed / 5.59 s, включая 27 новых сценариев. Диагностический набор:
47 passed, 1 skip / 4.51 s (настоящий Windows DPAPI проверяется на PLAN).
После дополнительной correlation-проверки итоговый общий gate из 31 файла:
**386 passed, 1 skip / 21.51 s**. Skip — настоящий Windows DPAPI; он входит
в предстоящий нативный gate PLAN. Отдельно 114 связанных input/Stop/receipt
проверок и независимые 10 correlation cases прошли. В расширенном прогоне
исправлены fixtures с отсутствующим final ASR и реальная регрессия восстановления:
Stop теперь сохраняет признак использованного/неизвестного расхода, поэтому
такой разговор не восстанавливается как «пустой». Его durable учёт не меняется.
Повторный lifecycle + correlation набор: 50 passed / 3.24 s.

Новые исправления пока не установлены. Следующий шаг — тот же 31-file gate
на PLAN, затем source-only update с неизменным permanent scope. Реальная
цепочка с экспертом и HUMAN_ACCEPTED остаются pending.

Приватные свидетельства PLAN: `owner-terminal-source-deployment-5322028d1e41.json`,
`owner-terminal-source-1795128034165177900/result.json`,
`owner-terminal-feedback-stop-1795128412200389500.json`,
`owner-terminal-feedback-events-1795128614139564100.json`,
`owner-terminal-idle-observation-1795128260367204900.json`.

Ниже — история подготовки; прежние требования нового окна/одобрения
заменены новым постоянным OWNER_DIRECT и не должны использоваться для повторного запроса разрешения.


## HOST-INTEGRATOR — постоянный тестовый терминал разрешён владельцем, 19 ноября

**Новое OWNER_DIRECT заменяет ожидание нового двухчасового окна ниже.**
Владелец прямо поручил: «Сделай мне, пожалуйста, постоянно работающий
тестовый терминал на устройстве. Без ограничения средств, я не прошу ставить
ограничения. Я хочу тестировать его столько, сколько я захочу. Пожалуйста,
убери все эти лимиты и давай включай, дай мне возможность протестировать».
Это разрешение на включение постоянного режима для той же физической колонки;
повторное одобрение времени, суммы или подготовленного SHA не требуется.

Реализуется отдельный профиль `sophia_owner_terminal`, новая учётная область
`sophia-owner-terminal-20261119`. В ней отсутствуют expiry, общие лимиты запусков,
ответов, экспертных заданий, speech attempts, символов озвучивания, токенов и
оценочной суммы. Realtime получает `max_output_tokens="inf"` вместо прежних 1024:
действует предел выбранной модели. Все старые разрешения, сроки и журналы
сохраняются; отключённое `sophia-joint-ready-20261119` не активируется.

Сохраняются учёт фактических/неизвестных расходов, точная привязка к устройству,
гостевой контекст, Stop/Mute, защита от повторного запуска одного запроса и
таймауты зависших операций. Технические границы отдельного экспертного задания:
90 секунд CLI, 6000 токенов контекста, 24 000 символов результата; один вход STT
до 180 секунд, один TTS-фрагмент до 1200 символов. Это не окна доступности
терминала и не общий расходный лимит. Провайдерские квоты аккаунтов остаются
внешними: выбран Antigravity/ARGON_DEEP; исчерпанный Codex не вызывается.

**Стадия: изменения и локальные проверки, установка постоянного допуска ещё
не подтверждена.** Свежая проверка PLAN 19:25 BRT: runtime `a21f2c3`, physical
ready, capture подключён, `scope_expired` на старом mount, 0 новых операций.
Прошивка `0.4.17-dev-sophia-ui-v4` и предпочтительный V4 wake сохраняются.
После Windows gate будет выполнено обратимое обновление source/mount с
сохранением WIP, старых политик и WAL-согласованных баз. Результат установки
и реального получения `available` колонкой будет записан в этот раздел.

Локальный целевой gate постоянного режима: **310 passed за 19.14 с**;
реальных provider/model calls не было. Проверены совместимость прежних finite
политик, бессрочный допуск после условного сдвига часов на годы, превышение
старых счётчиков/сумм, отзыв допуска, сохранение неизвестных расходов,
следующий wake после таймаута ввода и новая история экспертных задач после
восьмого результата. Исправлены nullable status и гонки очистки старых
RAM-результатов с подтверждением воспроизведения. Отдельный старый child-test
из расширенного expert набора воспроизводит прежний отказ в `HEAD.propose`
до нового кода; он не является новой регрессией и не изменялся в этом этапе.

При завершении/отмене вывода Gateway передаёт allowlisted сводку буфера в
существующий журнал без аудио/текстов. Сохраняются интервалы пакетов/receipt,
минимумы очередей и наблюдаемые счётчики пропусков. Настоящий DMA underrun
пока **not_instrumented**, пустая программная очередь — лишь косвенный признак.
PLAN подтвердил прежний opt-in этой колонки и retention 7 дней; краткое
наблюдение исполнителя больше не требуется для сохранения этих событий.

Первый Windows gate: 306 passed, 3 skipped, одна проверка продолжения после
эксперта завершилась слишком рано: тест ждал фиксированные 250 мс при
200-мс guard плюс асинхронное чтение политик/SQLite. В тесте ожидание заменено
на завершение самой guard-задачи с таймаутом 3 с и сохранением проверки
открытого ввода/правильного счётчика; производственные задержки не менялись.
До успешного повторного Windows gate production/mount не переключаются.

## HOST-INTEGRATOR — владелец подтвердил надпись на физическом экране, 19 ноября 18:30 BRT

Владелец сообщил: «Сейчас на экране время теста истекло». Это человеческое
подтверждение отображения сообщения после установки 0.4.17; оно относится
к экрану, а не к приёмке голосового ответа или всей экспертной цепочки.
Свежая read-only проверка PLAN подтверждает runtime `a21f2c3`, physical ready,
подключённый capture, закрытый ввод и `scope_expired`/`notice_rendered=true`.
В исходном совместном пакете по-прежнему 0 запусков, 0 ответов, 0 экспертных
заданий и 0 speech attempts. Срок 14:30:25 BRT не продлевался. Для живого
разговора остаётся одобрение нового двухчасового предложения, подготовленного
ниже; сообщение владельца о надписи не трактуется как разрешение нового окна.

## HOST-INTEGRATOR — причина короткого «Слушаю» устранена в нативном UI; 0.4.17 установлена, 19 ноября 17:28 BRT

**Текущее состояние:** PLAN загружает backend
`a21f2c39f0cd8c3e27e67b4dadd2040bec306e39`; физический Spotpear загружен с
`0.4.17-dev-sophia-ui-v4`. Wi-Fi, enrollment, подключение к PLAN и локальный
capture подтверждены; режим fast, mute выключен, серверный ввод закрыт.
Причина закрытия — **истёкшее время разрешения**, а не отсутствие wake:
шесть обращений владельца 16:47:58–16:51:29 BRT дошли до сервера после
окончания исходного окна **12:30:25–14:30:25 BRT**. Все расходы этого
совместного пакета остаются нулевыми. Три оставшихся запуска не продлевают срок.

### Что исправлено и сохранено

- Brain передаёт типизированный текущий допуск при подключении и изменении
  политики/режима; проверка простоя ограничена одним чтением в секунду.
  Известный expiry обозначается `realtime_budget_expired`. Текущий ввод и
  вывод не меняются при обновлении UI, включая ошибку самого preview.
- Gateway передаёт отдельное scoped `gobot_host_admission`. Прошивка показывает
  постоянное «Время теста истекло» в ожидании. При известном отказе она не
  обещает «Слушаю», но каждый wake всё равно передаёт серверу для окончательного
  решения. Старый путь ошибочно направлял причину в неактивный legacy UI.
- В веб-панели добавлены только русские пояснения двух новых кодов отказа.
  Кнопки, маршрутизация и порядок аудио не менялись.
- Предпочтительные `wn10_sophia`, `DET_MODE_95`, усиление, pre-AFE feed,
  sample rates, cooldowns, capture packer и playback fences сохранены.
  Проверены 27 неизменных защищённых исходников и шесть бинарных артефактов.
  Исправление keepalive каждые 5 секунд из предыдущего этапа сохранено.

### Реальная установка и восстановление

App 0.4.17: **3 689 968 байт**, SHA256
`d9c8cbb390da510dc8b94edf990b558cc23110d3d51bc9f1885311b849b39d0f`.
Остаток существующего app-слота — **438 800 байт**. Закреплённый ESP-IDF
собрал приложение без сети; приватная передача проверила итоговый SHA.
Установщик выполнил одну запись app по **0x20000**. Перед ней ROM подтвердил
полное совпадение реально установленной 0.4.16 с сохранённым образом отката.
После записи прошли ROM verify 0.4.17, повторная сверка partition/OTA и UART
boot/Wi-Fi/enrollment/idle. NVS, assets, bootloader, inactive app не записывались;
полного чтения flash/NVS и factory reset не было.

Строгий `tools/sophia_admission_app_install.py` принимает только пару
0.4.16↔0.4.17; обе стороны прошли files-only проверки. Сохранённый app отката:
`HOST-INTEGRATOR-private/sophia-unified-v4-0.4.16.bin`, SHA256
`c6a50457a7aeec8ade964c4fb83781a6e7610ad9558343a7f72d595a40e41102`.
Для восстановления после проверки отсутствия активного разговора передать
этому установщику текущий app 0.4.17 как `--current-image`/`--current-sha`,
сохранённый 0.4.16 как `--target-image`/`--target-sha`,
`--expected-current-version 0.4.17-dev-sophia-ui-v4`, `--port COM3`, новый
приватный `--report-dir`, уникальный `--attempt-id` и `--execute`.
Он вновь требует доказательство текущего app через ROM и неизменную разметку.
Флаг `--recover-known-boot-failure` ограничен только известным 0.4.17→0.4.16,
не разрешает повтор неизвестной частичной записи. Физический цикл возврата
0.4.17→0.4.16 в этом этапе не выполнялся: образ восстановления проверен на
реальном flash до замены; ранее 0.4.16 был загружен и проверен. Backend a21
совместим с ним. Исходная основа для source rollback — `b2f6093`, без возврата
журналов расходов из backup поверх новых данных.

### Проверки установленной связки

Общий gate: **226 passed за 15.45 с локально**; **223 passed, 3 skipped за
45.70 с на PLAN Windows**. Два Windows skip связаны с отсутствием права
создавать symlink, один — с отсутствием g++; все эти проверки прошли локально.
Новый native helper и прежний capture/playback fence test прошли; прошивка
собрана настоящим ESP-IDF toolchain. Проверки CLI были локальным mock Codex
и Antigravity `/permissions`, без model turns. JS прошёл `node --check`.

**150.015588 с непрерывного физического простоя — PASS**, без reconnect,
новых Gateway/USB ошибок, reset/fault или роста потерь кодирования.

| Проверка | Фактический результат |
| --- | --- |
| Gateway keepalive / управляющие сообщения | 30 / 30 за 150.016 с |
| Полученные локальные PCM-пакеты | 2501 за 150.016 с |
| Максимальная давность управления после прогрева | 4.929 с |
| USB подтверждения native admission | 28 за 135.751 с, revision 1 |
| Native статус и квитанция | known=1, allowed=0, scope_expired, notice_rendered=1 |
| Очереди encode/send/decode/output после прогрева | все 0 |
| encode_drops после прогрева | 0→0 |
| Свободная internal RAM | 100 147–101 387 байт |
| Свободная PSRAM | 3 951 372–3 954 068 байт |
| Audio input stack high-water minimum | 1312 байт |
| Новые B / ответы / эксперт / STT / TTS | 0 / 0 / 0 / 0 / 0 |

Ресурсы измерены в отдельном прогретом интервале **139.850 с**; за него
encoded_frames +2335, input_blocks +14 010. Это проверка непрерывного
локального capture и управления, **не проверка звучащего ответа**.
Квитанция `native_framebuffer_invalidated` и USB подтверждают работу нативного
пути рисования, не человеческое наблюдение пикселей или акустический старт.
COM3 закрыт после наблюдения, DTR/RTS не переключались; raw PCM и текст речи
не сохранялись. Сохранены WIP трёх деревьев, все прежние 63 политики,
21 usage ledger, одна БД профилей и две конфигурации, включая WAL backups.

### Конкретный оставшийся шаг

Первую живую фразу и полную цепочку **fast → cached marin → Antigravity →
marin → уточнение** ещё нельзя считать принятыми. Для последних шести
отказов нет endpoint, сгенерированного аудио, playback_finished или нового
ответа в контексте. Задержки речи, underrun и влияние проверки отдельного
имени на слитную фразу здесь не измерены. Codex model calls не выполняются;
эксперт остаётся ARGON_DEEP / Antigravity / `gemini-4-argon-medium`.

После завершения всех бесплатных исправлений подготовлен **выключенный**
пакет `sophia-joint-ready-20261119`, SHA256
`8b5492882d870d06bab45e1c4dc5bd152da54bcf11b98d9dee433db04705e112`:
те же $3 оценки API ($2 fast + $1 STT/диктор), 3 fast-запуска по 180 с,
2 задания Antigravity и **одно новое окно 2 часа после одобрения**.
Новых генераций служебного клипа и автоматических платных повторов нет.
Пакет не активирован, не смонтирован; его usage ledger не создан.
Добавлены только четыре новых disabled proposal/policy файла; прежние
данные не изменены. Исходный expiry `1795109425.9514828` остаётся прежним.
Новое окно требует согласия именно потому, что владелец разрешил одно
двухчасовое окно, уже завершившееся; это не запрос повторного разрешения
на код или прошивку. После одобрения выполнить свежую сверку и однократную
активацию этого SHA, запустить observer и дать первую контрольную фразу:
**«София, сколько будет два плюс три?»**. Следовать трём шагам
[JOINT_TEST.md](handoffs/sophia-unified-voice-2026-11-18/JOINT_TEST.md).

Приватные свидетельства PLAN: `joint-hang-feedback-1795118022781859200.json`,
`admission-ui-windows-tests-a21f2c39f0cd.json`,
`admission-ui-source-1795119465420930600/result.json`,
`sophia-admission-v4-0.4.17.transfer-receipt.json`,
`admission-ui-firmware-deployment-a21f2c39f0cd.json`,
`firmware-admission-install-20261119/preflight-20261119T202105Z-421cc09f/report.json`,
`admission-ui-observation-1795119831801617600.json`,
`sophia-joint-ready-proposal-receipt.json`. Дальше — исторические контрольные точки.

## HOST-INTEGRATOR — краткое «Слушаю» после истечения окна; исправление нативного статуса в работе, 19 ноября 17:07 BRT

Последний симптом владельца: после «София» экран на секунду показывает
«Я слушаю», затем снова «Я рядом». Шесть соответствующих wake **дошли до
PLAN** 19 ноября **16:47:58–16:51:29 BRT** и получили `admission_denied`.
Согласованное единственное двухчасовое окно закончилось в **14:30:25 BRT**;
его точный expiry `1795109425.9514828` не менялся. Все совместные счётчики
остаются нулевыми: 0 запусков, 0 ответов, 0 заданий эксперту и 0 STT/TTS.
Показатель `sessions_remaining=3` означает неиспользованные запуски,
а не действующее разрешение после окончания срока.

Детектор и управляющий канал в этом эпизоде работают: свежесть телеметрии
0.045–0.128 с, keepalive и PCM продолжаются. Это отличается от устранённого
ранее зависания HostControl после 121 секунды простоя. Подтверждён второй
дефект: Gateway отправлял причину отказа через legacy `custom/gobot.ui`,
но нативный host-v2 экран установленной 0.4.16 игнорировал эту карточку
из-за проверки неактивного legacy turn. Предварительное локальное
«Слушаю» сменялось `ready`/«Я рядом», скрывая отказ. Дополнительно статус
допуска не обновлялся на Gateway при истечении срока в тёплом простое.

Подготовлены переходный серверный `admission_status`, отдельное scoped
`gobot_host_admission` и минимальная нативная прошивка
`0.4.17-dev-sophia-ui-v4`. Известный запрет должен постоянно показывать
«Время теста истекло» без предварительного обещания слушать; очередной
wake всё равно передаётся серверу для окончательной проверки. Обновление
статуса не открывает ввод, не прерывает аудио и не расходует бюджет.
Модель `wn10_sophia`, `DET_MODE_95`, усиление, pre-AFE тракт и частоты
предпочтительного V4 остаются точной основой. Предусмотрены app-only
запись и строгий откат к проверенному бинарнику 0.4.16; новый бинарник
**ещё не установлен**. Runtime пока `5faea1d38b82b9841deafdaec16dfaf2504f775f`.

Сборка 0.4.17 прошла на прежнем private builder с закреплённым ESP-IDF и
отключённой сетью. App: **3 689 968 байт**, SHA256
`d9c8cbb390da510dc8b94edf990b558cc23110d3d51bc9f1885311b849b39d0f`;
свободно в app-разделе 438 800 байт. Проверены 27 неизменных защищённых
исходников и шесть бинарных артефактов; исходный app 0.4.16 сохранён.
Локальный общий gate: **226 passed, 15.45 с**; после финальной перестановки
защиты legacy protocol отдельно повторены два native firmware теста — PASS.
Независимая проверка выявила и устранила возможность, при которой исключение
фонового UI preview завершало maintenance: теперь оно даёт `unavailable`
без закрытия текущего ввода/вывода. Регрессии проверяют обе активные фазы.
Следующий шаг — native Windows gate, guarded source deploy и app-only flash.

Приватное свидетельство: `joint-hang-feedback-1795118022781859200.json`.
Первая реальная фраза, измерение плавности и экспертная цепочка не прошли;
для этих шести отказов endpoint/аудио/проигрывание не начинались и ответ
в контекст не добавлялся. Исходное окно не продлевается автоматически.
Завершаются доступные без платного запуска исправления и физические проверки.
Следующие разделы — предыдущие контрольные точки.

## HOST-INTEGRATOR — исправление простоя установлено и проверено на колонке, 19 ноября 13:42 BRT

Владелец сообщил: после вопроса о времени колонка показала «Слушаю» и осталась
в этом состоянии. Проверка PLAN установила: в активном совместном пакете
**0 запусков быстрого разговора, 0 ответов, 0 заданий эксперту и 0 STT/TTS**.
В журнале после активации есть ready/cloud_ready и ротация пустого транспорта;
событий принятого wake, endpoint или аудио ответа нет. Gateway продолжает
получать локальный PCM, однако счётчики управляющей телеметрии устройства
перестали обновляться. UART подтверждает Wi-Fi/enrollment/protocol_ready=1,
продолжающийся capture и отсутствие активного воспроизведения.

### Причина и граница доказательства

Сверены точные исходники установленной `0.4.16` с SHA из firmware manifest.
`HostControl()` молча выходит, когда `IsAudioChannelOpened()` возвращает false.
Эта проверка учитывает давность **входящих прикладных сообщений**, а отправка
локального PCM проверяет только фактическое WebSocket-соединение. Во время
простоя Gateway таких сообщений не отправлял; WebSocket ping не обновляет
этот прикладной таймер. Поэтому контроль и wake могут пропасть при продолжающемся
PCM. `HostSophiaWake()` успевает установить «Слушаю» до отправки wake, а
локальное состояние затем не получает завершения. UART дополнительно подтвердил активный guard: за 12 секунд получены
`Channel timeout 3693 seconds` и `Channel timeout 3698 seconds`. В точном
неизменённом vendor `protocol.cc` условие — целое число секунд `> 120`
(первое срабатывание на 121-й секунде). Исходники, реальный timeout, застывшая
телеметрия и нулевые серверные события устанавливают механизм текущего отказа.
Это не подтверждённый обрыв Wi-Fi и не исчерпание нового разговорного пакета.

Установлено исправление: scoped no-op keepalive Gateway → установленная прошивка
каждые 5 секунд. Оно не меняет экран, аудио, admission или модель пробуждения.
Для освобождения текущего зависшего локального состояния выполнен один
проверенный перезапуск при закрытом серверном вводе. Отдельно восстановлен
существующий 30-секундный
предел быстрого ввода после начала речи: direct-WS maintenance прежде не
проверял его, если endpoint не приходил. Это дополнительный подтверждённый
дефект кода, не причина данного эпизода с нулевым wake.

**126 регрессионных тестов прошли локально за 10.16 с и на PLAN Windows за
29.72 с**; независимая проверка подтвердила совместимость keepalive с точной
установленной прошивкой. Runtime **`5faea1d38b82b9841deafdaec16dfaf2504f775f`**
развёрнут и загружен. Колонка attached/ready/unmuted/fast, ввод закрыт.
Прошивка `0.4.16`, предпочтительный V4 wake, DET_MODE95, модель, усиление и
частоты сохранены. Сверены и сохранены WIP трёх деревьев, 63 файла
политик/proposal/activation, 21 usage ledger, одна БД профилей и две
конфигурации; SQLite скопированы с учётом WAL и проверены quick_check.
Проверки CLI использовали Codex local mock и Antigravity `/permissions`,
без реальных model turns.

### Физическая проверка исправления

**150.015 секунды непрерывного простоя прошли успешно** на том же Spotpear,
без реконнекта, новых timeout/fault/reset-событий и без роста encode_drops.
После превышения старого порога 121 с управляющий канал продолжал работать.

| Показатель за интервал | Результат |
| --- | --- |
| Отправлено прикладных keepalive | 30 |
| Получено управляющих сообщений колонки | 30 |
| Получено локальных PCM-пакетов | 2502 |
| Прирост encoded_frames | 2510 |
| Прирост input_blocks | 15 060 |
| Максимальный возраст управляющей телеметрии после разогрева | 4.798 с |
| Новые Channel timeout / ошибки наблюдения | 0 / 0 |
| Новый платный расход B / CLI / STT / TTS | 0 / 0 / 0 / 0 |

Контроль состоял из GET, чтения журналов расходов и USB `GOBOT_STATUS`,
DTR/RTS false; сырые записи звука и текст речи не сохранялись. До и после
измерения совпали все 63 политики, 21 ledger, профили и конфигурации.
Цифры PCM относятся к существующему локальному потоку, а не к отправке
речи в модель. Проверка простоя не является акустической приёмкой ответа.
Непрерывная контрольная фраза и экспертная цепочка ещё ожидаются.

Двухчасовое окно остаётся исходным: **12:30:25–14:30:25 BRT**, epoch
`sophia-joint-review-20261119`, SHA `def4605e26e9030519ec52c062a622222a09df4a153f7c30433d6e6edc8cee51`.
Продления, сброса расхода, автоповтора вопроса или платной проверки не было.

Для этой неуспешной реплики задержки wake → endpoint → first_audio_packet →
воспроизведение **не измеряются**, потому что сервер не получил wake. Нет
оснований приписывать задержку проверке одиночного имени, underrun или
токенам: генерация не началась. Ответ в контекст не добавлялся; физического
playback_finished не было. Ранее запущенный 10-минутный observer завершился
штатно без диалоговых событий, ошибок или сохранённого PCM.

Приватные свидетельства PLAN:
`joint-hang-feedback-1795105583142544600.json`,
`wake-state-1795105541128862400.json`,
`joint-idle-timeout-usb-1795105987178553500.json`,
`joint-human-observation-1795102530786758400.json`,
`idle-recovery-windows-tests-5faea1d38b82.json`,
`idle-recovery-source-deployment-5faea1d38b82.json`,
`idle-recovery-source-1795106172802713500/result.json`,
`idle-recovery-observation-1795106350208187200.json`.
Следующие разделы — предыдущие контрольные точки.


## HOST-INTEGRATOR — совместный пакет активирован; первая живая фраза ожидается, 19 ноября 12:31 BRT

Владелец явно одобрил точное ранее подготовленное предложение
`sophia-joint-review-20261119`, SHA256
`def4605e26e9030519ec52c062a622222a09df4a153f7c30433d6e6edc8cee51`:
оценка API $3 ($2 быстрый разговор, $1 распознавание/диктор), два задания
Antigravity CLI и одно окно 7200 секунд. Пакет **однократно активирован и
подключён** на PLAN. Окно: **19 ноября 12:30:25–14:30:25 BRT**;
точный `expires_at=1795109425.9514828`. Автоматического продления и платных
повторов нет. Старое Google-окно, его три запуска/девять ответов и все
предыдущие финансовые записи сохранены.

### Установлено и готово к первой фразе

- Загруженный runtime: **`248606d7fe9fcee23681c452dedba9c5cb8200fb`**.
- Физическая колонка подключена, ready, unmuted, fast mode; доступ к генерации
  открыт, ввод пока закрыт, активного эксперта нет.
- В новом пакете на контрольной точке **0 быстрых запусков, 0 ответов,
  0 экспертных заданий, 0 STT/дикторских попыток и 0 генераций клипа**.
- Голос marin; существующий кеш клипа проверен по SHA. Эксперт —
  Antigravity CLI / ARGON_DEEP / `gemini-4-argon-medium`.
- Прошивка остаётся `0.4.16-dev-sophia-unified-v4`; предпочтительный V4 wake,
  модель, DET_MODE95, усиление и частоты не изменены.
- Перед активацией сделаны WAL-aware копии SQLite с quick_check, проверены
  владельцы процессов и сохранность WIP трёх рабочих деревьев, прежних политик,
  журналов расходов, профилей и защищённых конфигураций. Из конфигурации
  подключения изменён только mount на новый одобренный epoch.

Для требуемого владельцем отчёта установлен узкий патч измерений. Он не меняет
платные лимиты, порядок выдачи аудио или условия завершения проигрывания.
**116 тестов прошли локально за 9.53 с; тот же набор на PLAN Windows — за
28.73 с.** Независимая проверка подтвердила ограниченность метаданных и порядок
фиксации контекста. Native CLI audits снова выполнены без реальных model turns:
Codex — локальная заглушка, Antigravity — `/permissions`.

### Измерения первой фразы и их границы

Для одного ответа собираются поступление wake в Brain, endpoint, первый PCM,
первый Opus-пакет, I2S driver-submit receipt, квитанция физического завершения,
фиксация услышанного контекста и последующее открытие ввода. Новое событие
`playback_receipt_received` пишется **до** `maybe_finish`; событие
`heard_context_committed` — после успешного нового перехода в сохранённое
состояние. Повтор после ошибочной записи не даёт ложного подтверждения.

`wake_fragment_pending` и `wake_fragment_question_ready` имеют время PLAN:
это позволяет измерить фактическое ожидание проверки короткой первой реплики.
Если ветка не применялась, ожидание этой проверки не приписывается разговору.
По одной фразе нельзя доказать контрфактическую разницу с отключённой проверкой.

Gateway сохраняет последние два ответа и до 64 progress-точек на ответ:
минимум/максимум очередей decode/output, наблюдения пустых очередей, интервалы
пакетов и квитанций, начало/конец и SHA идентификатора. Пустая программная
очередь не равнозначна аппаратному underrun: данные могут ещё находиться в DMA.
**Счётчик hardware underrun не инструментирован: `underrun_count=null`.**
I2S submit является цифровым признаком начала вывода, а не измерением первого
слышимого звука. Часы ESP и PLAN не вычитаются друг из друга.

Подготовлен ограниченный observer: только GET status, чтение уже существующего
журнала и `GOBOT_STATUS` по COM3 с DTR/RTS false. Он сохраняет фиксированные
числа/события/хеши, без PCM и транскрипций; заканчивает наблюдение через пять
секунд после первой fast-answer квитанции либо через 600 секунд. Его фактический
запуск проверяется отдельно перед сообщением владельцу «готов».

### Порядок, заданный владельцем

1. Одна непрерывная фраза: **«София, сколько будет два плюс три?»** Ожидается
   пять. Затем отчёт о задержках, проверке имени, очередях/обрывах и порядке
   physical finish → heard context. До отчёта не переходить к следующему шагу.
2. Отдельное «София», естественная пауза, затем известный вопрос.
3. Быстрый разговор → существующий клип marin → аналитический вопрос владельца
   Antigravity → диктор marin → уточнение. Свежий веб-поиск для этой задачи
   не требуется; аналитический вопрос задаст владелец.

Полная физическая и человеческая приёмка **ещё не пройдена**. Новое разрешение
активировано; повторного согласия на этот пакет не требуется. План и точные
пределы: [JOINT_TEST.md](handoffs/sophia-unified-voice-2026-11-18/JOINT_TEST.md).

Приватные свидетельства PLAN: `joint-observability-windows-tests-248606d7fe9f.json`,
`joint-observability-source-deployment.json`,
`owner-approved-sophia-joint-review-20261119.json`,
`sophia-joint-review-activation-receipt.json`, `joint-mount-deployment.json`,
`joint-mount-1795102218753645500/result.json`.
При откате нельзя удалять запись активации, заново запускать двухчасовое окно
или восстанавливать старую БД поверх текущего расхода. Следующие разделы
содержат исторические контрольные точки.

## HOST-INTEGRATOR — feedback fixes installed; original grant expired, November19 09:30BRT

### Current state and acceptance boundary

Runtime **`2acc142f414247af68aba679a1be77cebeb45631`** is installed on PLAN.
The guarded deployment passed after the native Windows gate. The physical
Spotpear remains on **`0.4.16-dev-sophia-unified-v4`**, app SHA256
`c6a50457a7aeec8ade964c4fb83781a6e7610ad9558343a7f72d595a40e41102`.
The owner's preferred V4 wake model, `DET_MODE_95`, pre-AFE path, gain and sample
rates are unchanged. The post-expiry checkpoint at09:30:05BRT has an attached,
ready, unmuted column, input closed, no active expert and
**`generation_allowed=false`**. The original finite Google window ended at
**09:27:13BRT on November19**. It was not extended, reset or replaced.

The owner used the earlier runtime and confirmed real waking and audible
responses. That supersedes the earlier synthetic-acoustic blocker below.
Full conversational acceptance is still **not passed**: the owner reported
unhelpful/current-fact answers, replies to a different question, interrupted
speech, a stuck listening display and misleading connection errors. After
rebooting the column, the owner observed the explicit exhausted-conversation
message. The newly installed fixes have passed free local/native and actual UI
checks; a new paid physical conversation on this source has not been performed.

### What the live evidence established

The prior runtime `4cf8c73` consumed all3 B starts and9 responses. Four responses
have exactly512 output tokens. Content-free events contain4 accepted wake events
and9 whole physical playback receipts, but only5 completed heard-turn records.
Direct WS lacked the WebRTC `output_buffer_started` marker used by the old
truncated-turn handler, so actual PCM could be prematurely classified as unheard
before its hardware receipt. The installed correction waits for physical
completion. Neither a playback receipt nor the corrected accounting proves
smooth or semantically correct speech.

The repeated refusals were **`board_estimated_budget_exhausted`**, not evidence
of Wi-Fi failure. Firmware rendered a generic connection notice when the Gateway
sent an error phase for this financial refusal. The installed Gateway instead
returns to the ready state and shows the specific allowance reason. It also
clears terminal input state and the post-playback RAM gate, which otherwise
could keep suppressing later activation. These are identified code defects;
not every reported interruption has a proven individual cause.

A read-only USB check before the owner's reboot showed Wi-Fi/enrollment1,
protocol ready, continuous capture, DMA drained, no observed fault/boot marker
and empty queues. Capture encode_drops11 were observed; hardware underrun is
not instrumented. After the reboot the old transport was detached with a
TimeoutError; no extra paid start occurred. The post-deployment checkpoint again
confirms the attached ready physical path. Historical network or packet-loss
causes are not ruled out.

### Installed corrections and verification

The installed patch closes finite input deterministically, distinguishes budget
rejection from connectivity, preserves visibility of a separate expert allowance,
fixes truncated-turn accounting against actual PCM and physical playback, and
retains bounded transport/response stop causes without speech content.

A narrow first short wake-fragment check waits for the existing ASR for at
most2s. Only an exact name-only result is skipped, without creating another
paid response or replaying previously forwarded audio. The following question
stays in bounded RAM and the original capture cursor. Independent race tests
cover early/late ASR, Stop, expiry, overlap, pending-state busy checks, input
arriving during asynchronous turn cleanup and a question already underway.
Content-free historical events do not prove that a particular early item
contained only the name; this correction has not yet had a new human voice trial.

The current-fact fallback now selects the exact approved `ARGON_DEEP` profile,
instead of being hardcoded to `SOL_HIGH`: Antigravity CLI with
`gemini-4-argon-medium`. General fresh-fact retrieval remains unavailable.
Google reasoning is not represented as verified web search, and the audited
CLI tool isolation stays intact. No real Codex or Antigravity inference was
initiated by this feedback diagnosis and deployment.

| Check | Actual result |
| --- | --- |
| Local combined source gate | **564 passed in18.95s** |
| Same native PLAN Windows gate | **564 passed in52.93s** |
| Guarded source deployment | `2acc142` installed; owned idle services and preservation checks passed |
| Existing HTTPS UI | **PASS** at1100x1400 and390x844; actual connected column, confirmed cloud configuration, Gemini identity, closed fast admission and explicit budget notice |
| UI side effects |0 microphone calls,0 voice WebSockets,0 controls clicked,0 JS/HTTP errors,0 horizontal overflow |
| UI preservation snapshot |62 policy files,19 ledgers,1 browser profile DB and2 configuration files unchanged |
| Deployment/final preservation |2 dirty main files,54 old policy files,19 ledgers,1 browser profile DB and5 protected files preserved |
| New physical conversational acceptance | **Pending**; no new funded trial on `2acc142` |

The installed interface is [the existing private HTTPS Sophia panel](https://plan.tailffc57c.ts.net/sophia).
Stop and Mute remain available when generation is closed. Before the old window
expired, the UI showed that the separate expert allowance still existed; after
expiry that allowance is also inactive. A second read-only UI visit at09:30:55BRT
passed in6.61s and verified the expired state explicitly: `expert_available=false`,
`realtime_budget_missing_or_expired`, with the exact notice
“Для этого источника нет действующего разрешения на платный разговор.”
The column remained connected, fast admission closed, and all UI side-effect
counters and preservation checks remained unchanged. The earlier09:24BRT desktop
and mobile screenshots were visually inspected. The preserved snapshot counts
refer to their respective scopes and are not additional tests to sum together.

### Actual accounting and prepared next step

| Original Google epoch only | Actual use / state |
| --- | --- |
| B conversation starts |3 of3 consumed |
| B responses with reported usage |9; estimate **$0.05887532** |
| Existing cached marin cue |1 generation; estimate **$0.0010728** |
| Combined reported estimate |**$0.05994812**, excluding unconfirmed separate input-transcription billing |
| B reservation |$1; retained reservation, not the actual invoice |
| Expert CLI / direct expert STT / expert narrator |0 /0 /0; the unused allowance expired with the original window |
| Original activation window |07:27:13–09:27:13BRT, November19; now expired |

No counter, old ledger, unknown-cost reserve or expiry was reset. The existing
verified cue remains cached; no second cue generation was requested. Empty
Realtime transport setup during restart is not represented as zero provider
connections, and the reported estimates are not a provider invoice cap.

The exact next joint-review proposal has been prepared on PLAN, **disabled**:

- Epoch: `sophia-joint-review-20261119`; variant `joint_review`.
- Proposal SHA256: `def4605e26e9030519ec52c062a622222a09df4a153f7c30433d6e6edc8cee51`.
- State: policy expiry0, no activation, not mounted, no usage ledger.
- Package:3×180s B,12 answers/start,1024 output tokens/answer and100000 observed
  tokens/start; B estimate$2. Two ARGON tasks and2×180s STT with the existing
  bounded marin narrator; speech estimate$1. Zero new cue generations; the
  existing verified cache is required. One2h window, no automatic paid retries.
- **The owner's approval of this exact $3 estimate package has not been received.**
  Earlier approval of the expired $2 package does not activate or refill it.

The remaining action before a new paid physical trial is approval of this
concrete proposal. Its known public phrases, expected results, ordering and
stop conditions are documented in
[JOINT_TEST.md](handoffs/sophia-unified-voice-2026-11-18/JOINT_TEST.md).
No paid trial should start merely from an ordinary status check or page visit.
The full fast→Gemini→marin→continuation sequence, long expert dictation and human
speech-quality acceptance remain pending.

### Evidence and recovery

Private PLAN evidence: `owner-feedback-source-deployment.json`,
`owner-feedback-windows-tests-2acc142f4142.json`,
`owner-feedback-final-checkpoint-1795091040446073300.json`,
`owner-feedback-final-checkpoint-1795091405983000300.json`,
`wake-state-1795091049144198500.json`,
`feedback-ui-1795091065563244800/report.json`,
`feedback-ui-1795091455621459300/report.json`, and
`sophia-joint-review-proposal-receipt.json`.
The earlier human-feedback checkpoints remain
`owner-feedback-1795089783421122500.json`,
`wake-state-1795089882398048600.json`, and
`owner-feedback-1795090651419226900.json`.
No microphone recording, raw household text or credential material was added
to these published documents.

The guarded deployment retains the previous source/configuration recovery and
WAL-aware financial backups. A rollback must preserve current financial history;
no old usage DB may be copied over it. Firmware was not rewritten in this
feedback deployment. The earlier physically verified V4 application rollback
and0.4.16 restore history remains below; a new source rollback is not claimed as
physically exercised by the UI check. Historical sections below describe their
own checkpoints and do not override this current state.

## HOST-INTEGRATOR — Google expert installed; physical acoustic activation remains blocked, 2026-11-19 (America/Sao_Paulo)

### Owner approval and provider correction, November19

The owner approved the separately prepared finite acceptance package: $2 local
API estimate, two CLI expert operations, and one two-hour window. Before
activation, the owner reported an exhausted Codex subscription weekly quota and
requested that expert routing use the project's existing Google CLI experience.
No Codex inference has been performed. The new Google allowance was activated
once at07:27:13BRT and expires at09:27:13BRT. The exact fixed marin cue was
generated once and cached; its measured-usage estimate is$0.0010728, pending0.
No expert job or B response has run at this checkpoint.

Fresh native metadata on PLAN confirms that the existing operational Google
route is project-local Antigravity CLI1.5.3 with `ARGON_DEEP`:
`gemini-4-argon-medium`, effort `medium`, transport `stream_json`. Its current
account catalog contains that exact model. Direct Gemini CLI0.67.0 repeats
`gemini_account_ineligible`; it is not revived or used as a fallback. The
requested Pro tier is not presented as an exact model identifier: this account's
verified model is Gemini4 Argon. Metadata proves registration and OAuth state,
not remaining quota or live answer quality.

The old disabled SOL_HIGH proposal remains immutable and unactivated. The separate
`sophia-unified-gemini-20261119` proposal binds only `ARGON_DEEP`, with the
same approved operation, time, token, character and dollar limits. Its exact SHA
is`b1dfd8a1973188a21a5dd525492fa01b6a291d8286c4ca9435c09fa4d58903f6`. Preparing,
activating, mounting and spending are separate audited steps. Existing B/C/phone
policies, ledgers and HOST-A work are preserved. The installed physical app and
the owner's preferred V4 wake path remain unchanged.

The installed source corrections bind explicit expert STT and
fast handoff to the server-approved profile; admit only verified Antigravity
answer events to the narrator; show the actual expert identity in Sophia; and
retain content-free whole-device playback completion evidence. The public-stimulus physical acceptance did not pass: no wake was accepted,
so the real expert/STT/conversational narrator paths have not yet run.
Earlier “paid acceptance blocked” entries below describe the previous checkpoint,
not a new permission request.

The combined local mock gate passes **204 tests in9.78s**, including Antigravity
stream framing, exact expert admission, STT cancellation races, accounting,
physical playback metadata, Gateway mode confirmation and browser controls.
Independent review found no remaining blocker. The first combined run exposed
10 older fixtures without explicit offline Codex metadata; those fixtures were
corrected without weakening the production admission check. The same native PLAN gate passes**204 tests in31.84s**. Source
`4cf8c73b27a2b4690ae8200be20ed4be50076d70` is installed after WAL-aware
backups and preservation checks. Fresh Antigravity native `/permissions` evidence
confirms the required denies with0model turns/tokens; the Codex isolation check
used one local mock request and0real model requests. Firmware is unchanged.
The approved mount passed. The bounded physical attempts and their blocking
result are recorded below.


### Current installed checkpoint

| Item | Actual state |
| --- | --- |
| PLAN runtime source | `4cf8c73b27a2b4690ae8200be20ed4be50076d70` |
| Physical Spotpear app | `0.4.16-dev-sophia-unified-v4`, SHA256 `c6a50457a7aeec8ade964c4fb83781a6e7610ad9558343a7f72d595a40e41102` |
| Wake basis | Owner-preferred installed V4: unchanged `wn10_sophia`, `DET_MODE_95`, pre-AFE feed/gain/rates |
| Owner interface | [Existing private HTTPS /sophia](https://plan.tailffc57c.ts.net/sophia); actual desktop/mobile and explicit guest Connect/reload checks passed |
| Current physical connection | At08:03BRT: protocol2/cloud ready, one attached session, unmuted, fast mode, input closed, no active expert;33,225 capture packets received |
| Paid generation | New finite Google scope mounted; B0/3 starts, expert0/2 jobs, STT0; cue1 settled at$0.0010728 |
| New finite proposal | Google ARGON_DEEP; mounted, activated07:27:13BRT, expires09:27:13BRT |
| Acceptance boundary | Physical free fixture and earlier app rollback passed; exact marin cue cached; three public acoustic stimuli produced no accepted wake. Real Gemini conversation/STT/narration and human acceptance remain unverified |

The [integration branch / draft PR14](https://github.com/anpavel84-afk/gobot-home/pull/14)
contains the running source. Google source deployment and guarded mount passed,
with old policies, financial history, work-in-progress and firmware preserved.
The earlier deployment history below is superseded by this current checkpoint.

Actual private HTTPS Chrome validation at07:34BRT passed on1100x1400 and390x844:
“Эксперт Gemini”, exact`Antigravity CLI · gemini-4-argon-medium`, connected/ready
column and active finite admission. No controls were clicked, microphone and
voice-WebSocket attempts were0, JS/HTTP errors0, overflow0. All58 discovered
policies,19 usage ledgers,1 browser profile DB and2 configuration files matched
before/after. Both screenshots were inspected. Private receipt:
`HOST-INTEGRATOR-private/google-ui-1795084472298201700/report.json`.

### Physical acceptance blocker and exact next action, November19 08:03BRT

Three bounded public acoustic attempts produced **no accepted wake** and no new
B/CLI/STT operation:

1. Combined offline Zira/Denis WAV, with an immediate question.
2. The previously successful native SAPI Zira configuration, Rate-1/Volume60,
   through the current default output; the default was an HDMI monitor endpoint.
3. One separately pinned SAPI.SpVoice instance using the existing Speakers
   endpoint, with no change to Windows default audio, master volume or firmware.

The second and third attempts were allowed only after exact immutable evidence
that all previous attempts had0 wake and unchanged0 B/CLI/STT/narrator usage.
They are distinct local acoustic checks, not paid provider retries. Fixed
one-shot markers, both old failed reports and their SHA values are preserved.
The speaker-specific attempt also failed; the default HDMI route is therefore
not established as the sole cause. No further synthetic variants remain running.

Fresh read-only USB status confirms the installed app0.4.16, Wi-Fi/enrolled1,
muted0, phase0, wake_running1, continuous LAN capture and `dma_drained=1`, with
no boot marker or fault. The existing five-second `SOPHIA_PCM_TELEM` reports
mode95, initialized feed and increasing frame totals (156–157 frames/window),
gaps0 and read_fail0. All four output/capture queues are empty and encode drops0.
These observations establish a live capture/KWS input path; they do not prove
that the synthetic word was acoustically recognized or heard clearly. No
microphone PCM, personal transcript or training sample was recorded.

**The next required action is one live utterance by the owner near the physical
column:** “София, сколько будет два плюс три?” Then report whether its display
reacted and whether a spoken answer followed. The current panel is already in
fast mode and unmuted. This distinguishes the remote synthetic stimulus limitation
from a real owner wake failure. Firmware model, DET_MODE95, gain/rates and the
owner-preferred V4 wake behavior have not been retuned in response to these tests.
The complete fast→Gemini→marin→followup and92-second expert dictation scenarios
remain pending; neither technical nor human conversational acceptance is claimed.

### Accounting and preservation at the checkpoint

| New finite scope only | Actual use | Remaining |
| --- | --- | --- |
| B conversation starts |0|3×60s|
| Expert CLI jobs |0|2×90s, ARGON_DEEP only|
| Explicit expert STT |0|2×180s|
| Conversational narrator responses |0|12, total6000chars|
| Exact fixed marin cue |1,23chars|0 new generations|
| Measured cue usage estimate |$0.0010728|pending speech reservations0|

The new window was activated once at07:27:13BRT and expires at09:27:13BRT on
November19. Limits are local estimates, not a provider invoice cap. No grant,
expiry, attempt or unknown-cost reserve was reset. No real Codex inference or
Antigravity task has been executed in this acceptance. Empty Realtime transport
configuration occurred and is not represented as zero provider connections.

Final read-only preservation check passed: both dirty main-tree files, all51
previous policy files,16 previous usage ledgers, the existing browser profile DB
and five mounted/protected files match their saved expected state. The old
SOL_HIGH proposal remains disabled, expiry0, without activation. The installed
runtime is `4cf8c73`; the later documentation checkpoint does not restart it.

Private evidence on PLAN:
`google-source-deployment.json`, `google-mount-deployment.json`,
`google-source-windows-tests-4cf8c73b27a2.json`,
`google-final-checkpoint-1795086191158039100.json`,
`wake-state-1795085310298176700.json`,
`sophia-meter-baseline-1795085649022412700.json`,
`sophia-meter-senary-1795086033403267400.json`, and the three immutable
`paid-acceptance/sophia-unified-gemini-20261119-fast_handoff-*.json` reports.
Raw audio, private keys and these private runtime files are not published.
Existing firmware recovery below retains the actual verified V4 rollback and
0.4.16 restore pair. Backend/mount backups retain old configuration bytes and
WAL-aware database copies; a recovery must preserve current financial history,
not copy an old ledger over it.

### Final deployment and verification, November19 06:35BRT

- Native isolated PLAN Windows gate at `9d8d6bb`: **133 passed in23.21s**.
  Covers the changed lifecycle/API/direct transport, cancellation, accounting,
  content-free journal and browser UI. The earlier209-case merged gate at
  `e7546bc` is historical supporting evidence, not another133 added to a total.
- Guarded deployment from `e7546bc` passed. Original command/cwd ownership and
  idle state were checked; all six listeners were absent before the fast-forward.
  Fresh WAL-aware SQLite backups passed quick_check. **16 discovered usage.sqlite
  ledgers and51 policy files**, existing browser profiles, protected configs and
  dirty source hashes matched after restart. No DB backup was restored over live
  history. Codex offline audit again passed with tools[], one local mock request
  and zero real model requests. Firmware and grants were unchanged.
- Actual private HTTPS Chrome check passed at1100x1400 and390x844. Explicit
  Connect created exactly one isolated guest, preserved all previous profiles,
  and retained the same Secure/HttpOnly/SameSite cookie after reload. Repeated
  Connect was idempotent. Start stayed disabled with
  `exact_authorized_client_required`; **getUserMedia calls0**, JS errors0,
  horizontal overflow0, browser sessions0. Policy and usage-ledger hashes remained
  unchanged. All four screenshots were inspected privately.
- The first UI probe reached a physically connected column while its cloud setup
  was still pending, then attempted source selection too early. The UI rejected
  that change. Its failed report was retained; the runner now waits for actual
  configuration confirmation before switching source. The corrected check passed
  in9.21s, without changing product code or granting microphone access.
- One actual Gateway-only restart exercised physical detach/reattach in62.19s.
  The same logical session and conversation returned; the provider transport
  remained at epoch1, detached age cleared and maintenance stayed running. No
  input opened, generation or expert job started, or policy/ledger changed.
  This confirms physical reconnection, while the13 accelerated lifecycle cases
  exercise the multi-hour idle and expiry boundary without a multi-hour wait.
- Final read-only checkpoint observed fresh packets1,419 since that Gateway
  restart, input/task stack HWM1,312bytes, internal free81,307bytes and PSRAM
  free3,944,772bytes. Encode/send/decode/output queues were0, encode drops0,
  Gateway errors0. Physical acoustic onset and underruns are not measured here.
  The prepared proposal is still disabled/expiry0/no activation/no attempt rows;
  the exact expert cue remains missing and runtime generation remains false.

Private evidence under `C:\Users\PLAN\gobot\HOST-INTEGRATOR-private`:
`browser-binding-windows-tests-9d8d6bb01452.json`,
`final-source-deployment.json` and its immutable `final-source-*/result.json`,
`sophia-binding-ui.json`, `empty-reconnect-1795080763406623600.json`, and
`final-checkpoint-1795080911423509600.json`. Only source and this factual record
are published. No new paid response, STT, narrator/cue generation or real CLI task
was executed; real empty provider configuration was used and is not called zero
provider connections or a verified zero invoice.

### Long-idle recovery finding and correction

Read-only content-free journal evidence from PLAN confirms `transport_rotated`
at05:03:30.335UTC, an error whose preserved code is `other` at05:30:51.133UTC,
`transport_disconnected` at05:30:51.175UTC, and `closed` with reason
`detached_expired` at05:30:51.378UTC. Thus this session expired203ms after the
disconnect. The code incorrectly measures detached retention from last input or
creation rather than the time of detachment. The cause of the original transport
disconnect is not recoverable from this bounded journal and is not attributed to
the rotation27minutes earlier. The private evidence is
`HOST-INTEGRATOR-private/idle-lifecycle-diagnostic-1795079936057072100.json`.

The implemented correction measures a full retention period from detach, checks
for a concurrent reattach, and permits bounded replacement of a closed session
only when it is provably unused. Used/uncertain/explicitly closed conversations
must retain their terminal state and reservations. Independent review also found
that a prewarmed replacement must revalidate the same spending scope before use.
At this check all inputs and expert jobs are inactive; historical B reserve
`0.3333333333333333` and reported response estimate `0.005838` are unchanged.
No new paid grant is activated. No firmware write is required for this correction.
The focused lifecycle/API/direct-transport/privacy gate passes42unique tests,
including13new lifecycle cases and2new API cases. Independent review repeated
the13lifecycle cases and passed. The correction is installed in `9d8d6bb`, with
the native133-case and physical reconnect evidence above. The prior guarded
deployment stopped before touching services when it found the unexpected zero
session state; investigation and correction preceded the actual update.

The owner authorized implementation and reversible deployment of the unified
Sophia / B_WS / Codex / marin conversation on the existing PLAN and Spotpear.
The owner additionally confirmed that the **currently installed wake behavior is
the best version and must be retained**. The November 18 handoff's V3 baseline is
superseded by fresh physical evidence below; its architecture requirements remain.

- PLAN remote execution is available. The only production Gateway listens on
  the existing LAN port 18789; Brain/Bridge/voice/images retain their loopback
  ports. Browser Voice Lab remains on its existing HTTPS path and loopback18811.
- Initial baseline COM3 status: `0.4.14-dev-host-b-sophia-mic-v4`, WiFi1, enrolled1,
  muted0, phase0, wake_running1, upload0. Three bounded status responses were
  observed; no personal audio was recorded and no provider call was made.
- The matching preserved V4 app is **3,668,912 bytes**, SHA256
  `254793df0426fecdfafbe5047674aef896568c236dd58330b6e4a47ff9c311a2`.
  The existing builder's matching source/app were located. V4 uses the official
  `wn10_sophia` with **DET_MODE_95**; published V3 used DET_MODE_90. Do not replace
  V4's model, sensitivity, microphone gain, sample rate or detector feed with V3.
  Fresh ROM app verification is still required before a new app write.
- Private hash-verified source backup on PLAN:
  `HOST-INTEGRATOR-private/preflight-20261119T012523Z`. Preserved all64 dirty/new
  HOST-A files, both dirty primary-tree files, and HEAD/status of HOST-B. Source
  trees were unchanged by backup. Private configs/media/ledgers remain private.
- Integration branch `feat/host-integrator-sophia-unified-20261118` starts from
  the actually running backend commit `ec09960836a881e2312d1191a6607b486c997f58`,
  selectively incorporates HOST-A public transport source and all64 preserved
  HOST-A WIP source files, and retains HOST-B's Sophia source evidence. The docs
  launcher branch is **not** the implementation base. Original worktrees remain.
- Current B status: disabled, `board_budget_inactive`, active_sessions0. C stays
  disabled, `live_previous_finalization_unconfirmed`, active_sessions0. Historical
  B/C ledgers and Browser Lab metered-v2 allowance are not interchangeable.
  No budget/expiry/count has been reset or enlarged. Real paid end-to-end tests
  require an applicable active grant; accessible implementation/free verification
  continue while the exact existing policies are checked.
- Direct B_WS is implemented inside the existing Brain, with separate empty
  transport and paid-operation admission, original per-source ledgers, bounded
  pre-roll and one output owner. Expert jobs own their lifecycle, verified answer
  deltas stream through the existing formatter/narrator, and the physical receipt
  controls continuation. Stop/Mute drop cancelled audio, including queued audio.
- Free merged expert/legacy gate: **173 passed**. API/Gateway/private-panel gate:
  **10 passed**. Budget/direct/audio focused checks also pass; these overlapping
  sets are not added together. Provider/latency/human acceptance is not inferred
  from synthetic fixtures. Native PLAN headless Chrome subsequently verified
  the installed desktop panel; the Linux renderer was unavailable.
- Exact service cue `Передаю задачу эксперту` is **absent** from the inspected
  100-entry private PLAN cache. Runtime lookup checks text/model/voice/SHA and
  reports missing; it never generates a paid clip on cache miss.
- The new `/sophia` panel is mounted in the existing Browser Lab application;
  its comparison link preserves the previous Browser Lab and its own budget.
  The public direct-browser WS contract is implemented, but this comparison
  link does not imply an installed unified browser-microphone session.
- Deployment backup on PLAN: `HOST-INTEGRATOR-private/deploy-20261119T020547Z`.
  Configs and the two Browser Lab entry files are hash-verified; SQLite backups
  use the backup API with WAL and pass quick_check. All Brain/native sessions
  and the Gateway were idle; no Browser Lab client was connected at this check.
- Source published through commit `9d8d6bb014524f830815152d769d58e9c919331e` in
  [draft PR #14](https://github.com/anpavel84-afk/gobot-home/pull/14). The actual
  runtime base is retained; current master is an ancestor, with no merge conflict.
- Candidate **0.4.15-dev-sophia-unified-v4** built from the exact V4 tree:
  **3,687,984 bytes**, SHA256
  `9bd0daa300f30db3f3c90686caec0ab4aa4765b278edc1650c2da2e1bed26653`.
  Slot reserve **440,784 bytes**. Original V4/model/SDK/AFE/partition inputs remain
  byte-identical; cold connection setup now uses a bounded worker so wake/UI do
  not wait for the handshake. No bootloader/partition/NVS write is needed.
  **REJECTED on physical boot:** the added 1,920-byte capture packer exhausted
  the existing `audio_input` task stack. UART repeatedly reported stack overflow
  and reset `0xc / RTC_SW_CPU_RST`; Wi-Fi did not become ready. This was not a
  model/threshold change. The failed app, source and logs are preserved privately.
- **Actual rollback PASS:** exact V4 `254793df...` was restored app-only after
  fresh current-image ROM verification. Target ROM verification, unchanged table
  and OTA metadata, and V4 UART Wi-Fi1/enrolled1/idle all passed. No NVS, assets,
  inactive app, bootloader or partition write was performed. The repaired
  0.4.16 moves the new packer off the task stack and is now installed below.
- Fresh isolated Windows check on PLAN: **125 passed**; two symlink creation
  cases hit Windows privilege error 1314 before reaching application code.
  Tests now skip only that unavailable OS capability (Linux cases pass); the
  installer security checks and system privileges are unchanged. The Windows
  installer rerun completed **29 passed, 2 skipped** for that OS capability.
- Earlier backend/UI checkpoint **installed** at `1455b7aa0ffc2f58d9e8bcd48aec21525eac8849`, all six
  original ports healthy. Existing Browser Lab remains in its original worktree.
  `/sophia` rendered correctly in native PLAN headless Chrome. Fresh Codex offline
  isolation audit: tools[], one local mock HTTP request, zero real model requests,
  OAuth present and current source policy digest verified.
- A follow-up recovery correction keeps the Gateway logical conversation stable
  across restarts, scopes wake deduplication to capture epochs, and permits only
  bounded empty-setup retries. It never replays input or resets paid operations.
  The exact known failed candidate can now use a narrow V4 recovery flag while
  retaining all ROM/layout checks. Focused recovery/backend tests: **82 passed**.
- Repaired **0.4.16-dev-sophia-unified-v4** built successfully from the same
  verified V4 basis: 3,687,296 bytes, SHA256
  `c6a50457a7aeec8ade964c4fb83781a6e7610ad9558343a7f72d595a40e41102`.
  The capture packer now lives in task-owned static storage. ELF disassembly
  confirms `AudioInputTask` frame sizes: V4 592 bytes, failed candidate 2,656,
  repaired candidate 704. Its original 12,288-byte task stack is unchanged.
  Device resource telemetry now preserves the actual stack high-water mark in
  bytes for the physical load check. Final source/native checks: **8 passed**.
- **0.4.16 installed:** fresh current-V4 ROM match, app-only write and target
  ROM verification passed; live partition/OTA metadata remained unchanged.
  UART confirmed Wi-Fi1, enrolled1, muted0, wake_running1. The initial 24-second
  observation had zero reset/overflow/fault markers. Negotiated v2 capture and
  the empty B_WS configuration became ready, with generation forbidden by the
  expired grant. At 667 received packets, encode drops were zero, queues empty,
  and the measured input-task stack high-water mark was **1,312 bytes**.
- The first 120-second free fixture completed whole/segment DMA playback,
  guard-then-capture, cancel, mute and fresh-epoch unmute. Its overall result was
  **FAIL** because deadline shutdown was classified as an unexpected TCP close.
  That report is retained. A second bounded run records explicit close codes;
  normal server-initiated deadline shutdown is distinguished from early loss.
  Closure guard cases: **22 passed**. The production Gateway is restored in the
  runner's finalizer. No cloud/provider is available to the fixture.
- **Repeated 120-second hardware fixture PASS:** all six physical steps passed,
  24,456 real capture samples reached the local fake peer at 24 kHz, and two
  distinct capture epochs were confirmed. The final close was explicitly sent
  by the server with code1001; the device supplied no close frame. No unexpected
  error remained. Under capture/output/mute/reconnect load, encode drops were
  zero and the input-task stack high-water mark stayed **1,312 bytes**. Actual
  acoustic onset/underruns are not measured by this DMA-based fixture.
  Production subsequently reconnected with protocol2/cloud_ready, zero errors,
  generation_allowed=false. Post-fixture UART confirmed muted0/wake_running1.
- One public offline PLAN SAPI/Zira utterance `Sophia` produced one physical
  wake. ESP callback-to-LVGL-refresh-ready measured **62.2 ms**. Inspection of
  the pinned display implementation confirms that its legacy `ui_visible` wire
  event is `LV_EVENT_REFR_READY`, not first visible pixels or the final panel
  DMA completion. The Gateway diagnostic is renamed accordingly; the actual
  visible-start <50 ms goal remains **unconfirmed**. This is a single synthetic
  timing sample, not human wake-quality acceptance. Admission correctly returned
  `realtime_budget_or_consent_required`, input stayed closed, the paid budget
  snapshot stayed identical, and the explicit Stop control was acknowledged.
- Board-admission source correction is complete: B_WS retains the existing
  board PublicExpertBudget, and separate STT/narrator/cue holds live in the same
  board usage database. A new acceptance profile and operator proposal helper
  are disabled by default; no existing grant, identity, expiry or ledger is
  borrowed or reset. The proposed new STT scope is explicitly 2x180s; historical
  hardware A remains 26s. No new epoch has yet been activated or mounted.
- Final board/direct regression gate: **172 passed**, including 24 concurrent
  cancellation/ownership cases. An independent review reproduced and verified
  fixes for Stop racing a pending followup and a new expert wake racing the old
  guard. Late STT cleanup cannot erase a newer input queue. Mock integration
  covered 61s PCM, both explicit expert entry routes, two CLI jobs, narration,
  physical-ACK-driven continuation and three finite B starts. PHONE attempts
  remained zero; permanent expert_results remained empty.
- The same 172-case gate passed on native PLAN Windows in the isolated checkout
  at `0999187bcbf9194b2c6f7bc9eed3c93d002b49ed`, before the final UI/streaming
  checkpoint and the final deployment below.
- A concrete finite acceptance proposal is now prepared **disabled** on PLAN:
  epoch `sophia-unified-20261118`, SHA256
  `7ab02ebb54bfb3235a7b9549c27c684126e9269f630d4c88e4049fe3af8ef644`.
  It proposes 3x60s mini/marin B starts, 2 SOL_HIGH jobs up to90s, 2x180s Live
  Transcribe, 12 narrator Responses/6000 characters total (3000/job), and one
  exact service-cue generation. The proposed API estimate is $2 ($1 B + $1
  STT/narrator/cue), not an existing allowance or guaranteed provider invoice
  ceiling. All three policies remain disabled with expiry0; no activation record
  exists. Existing mount/Gateway hashes and the board budget snapshot matched
  before/after preparation. Only a separately approved exact proposal can start
  its one-time two-hour validity; nothing is activated by this preparation.
- Read-only PLAN Codex readiness confirms installed/OAuth/isolation and actual
  metadata for SOL_HIGH (`gpt-6.1-sol`, high). This is readiness evidence, not
  spending authorization or proof of a real completed CLI task.
- The actual browser-microphone leg is source-complete in the same panel, with
  server-owned existing identity, independent admission and explicit Start.
  A 60-second synthetic answer passed with output credit capped at four100ms
  frames; control processing remains independent of a blocked media writer.
  The input worklet caps unconsumed audio at eight40ms frames, then fails closed.
  Page load/source selection does not open a microphone. Browser-specific gate:
  **35 passed**, including18 Node scenarios; independent review passed.
- Long-output review also found that the existing expert/speech timeouts counted
  consumer playback waits. CLI production now retains its original deadline,
  independently of playback, with a bounded RAM text spool. Narrator provider I/O
  retains its cumulative45s budget, paused only across consumer yield. Delivery
  and context-send stalls are bounded to5s; unsuccessful sends do not mark the
  context delivered. Stop closes both tasks. **10 focused cases passed**, and an
  independent review reproduced the context-stall fix without remaining tasks.
  Actual CLI/provider limits, grant expiry, reservations and counts are unchanged.
- Final merged Linux source gate: **209 passed**, covering the browser, shared
  Speech/ExpertJobs legacy paths, board admission, cancellation, context retention
  and direct WS. This includes the above overlapping focused sets.
- The first native final gate at `6a4ea48` returned **206 passed, 3 failed** in
  the accelerated deadline tests, before production deployment or source push.
  A bounded PLAN measurement found requested3ms sleeps took8.4-17.0ms; the test's
  40-80ms windows also included local narrator preparation. Tests now explicitly
  wait for entry into the blocked operation, use a sufficient scheduling margin,
  and still require real timeout/cancellation and consumer waits longer than the
  whole synthetic provider budget. The corrected10-case module passes locally;
  runtime90/45/5s limits are unchanged. The failed report remains private on PLAN.
- **Earlier native PLAN gate: 209 passed in44.76s**, at `e7546bc`. This same source
  was then published and installed. Deployment verified idle legacy/board/browser
  state, preserved dirty-source/config/mount/keys/Lab entry hashes, refreshed the
  actual Codex offline audit (tools[], one mock HTTP request, zero real model
  requests), and restarted the six original listeners. Runtime reports the exact
  target commit. Budget snapshot before/after is identical; firmware was unchanged.
- **Earlier native PLAN Chrome / real HTTPS verification PASS at e7546bc.** The actual owner URL
  rendered desktop1100x1400 and mobile390x844 without horizontal overflow or JS
  errors. The column showed connected / spending disabled, with Stop/Mute usable.
  Selecting the browser showed the actual `browser_binding_missing` condition
  and disabled Start; page load and source selection made **0 getUserMedia calls**.
  No other identity or allowance was substituted. All three screenshots were
  inspected privately. Review then identified that this Serve proxy presents
  loopback for all browsers and had no supported initial guest-binding route.
- That concrete setup gap is source-corrected: explicit **Connect this browser**
  creates a distinct guest through the existing DeviceStore, with a signed30-day
  HttpOnly/Secure/SameSite host-only cookie. Status/control/WS use that exact scope
  without a shared-peer fallback. No owner/adult/private-memory permission or
  expense grant is created; no microphone/provider starts. Existing valid Connect
  is idempotent without renewal. Local gate **55 passed**, including18 Node cases;
  independent implementation review passed. The55-case gate also passed natively
  at `6a44169`; installation and explicit Connect-only verification passed with
  the combined `9d8d6bb` release as recorded above.
- The earlier e7546bc post-deployment telemetry confirmed protocol2/cloud_ready, increasing
  physical capture packets, muted=false, input_open=false, generation_allowed=false,
  expert_active=false and zero Gateway errors/encode drops. All four device queues
  were empty; stack HWM remained1,312bytes. Protected hashes and the old B snapshot
  matched again after UI verification. Evidence is private on PLAN:
  `final-source-deployment.json`, `final-ui-deadlines-windows-tests-e7546bc29d9d.json`
  and `sophia-final-ui.json` under `HOST-INTEGRATOR-private`.
- `SOURCE_IMPLEMENTED`: core present and published. `BUILT`: backend passes;
  0.4.15 failed physical boot; repaired 0.4.16 built and installed.
  `INSTALLED`: unified backend/UI and V4-derived 0.4.16 on the physical column.
  `HARDWARE_TESTED`: exact V4 rollback, successful repaired boot, complete free
  fixture and production reconnect. Real provider speech remains pending.
  `HUMAN_ACCEPTED`: owner-reported V4 wake quality; unified conversation pending.

Next required owner action: approve the exact disabled proposal above before its
one-time activation and the missing service-cue / provider / physical conversation
acceptance. The old B grant expired at **2026-11-18 01:35:47 America/Sao_Paulo**;
its two nominal unused starts do not remain spendable. Its retained reservation
estimate is **$0.333333333333**, distinct from the reported response-cost estimate
**$0.005838**; missing STT finalization is not silently settled. The renewed test
would be a new two-hour scope, not a renewal or reset of this old allowance.

The prepared operator action is `scripts/sophia_voice_grant.py authorize --epoch
sophia-unified-20261118 --owner-approved-proposal-sha256 <the exact approved SHA>`.
Only after that authorization may the operator explicitly generate the one fixed
cue, verify its cache, back up and mount the new profile while idle, and perform
the bounded column acceptance. Preparation itself authorizes none of these calls.

The Gateway's negotiated new-protocol configuration remains enabled; a V4 rollback
retains the legacy contract. Exact app images and the install manifest snapshot
are private on PLAN. No original configuration was overwritten without backup.
Keep the expired B grant, expert prohibition and C debt unchanged. No paid model
generation/STT/real CLI request has been made by HOST-INTEGRATOR. Real empty
provider transport setup has been verified and is not described as zero provider
connections.

### Operator continuation and recovery checkpoint

Production checkout: `C:\Users\PLAN\gobot\GoBotHome`, branch
`feat/host-integrator-sophia-unified-20261118`; runtime code remains `9d8d6bb` after
the documentation-only checkpoint. At06:35BRT the six service ports/PIDs were
18781/24512,18782/27248,18783/10368,18784/6728,18789/25372,18811/19152.
Gateway and the original Browser Lab keep their recorded cmd/cwd. Re-read process
ownership before any later stop; these PIDs are evidence, not permanent handles.
The only primary tracked WIP remains `AGENTS.md` and
`firmware/spotpear/microwake/record_raw_usb.py`; their content hashes match.
Original HOST-A/HOST-B worktrees and the64-file HOST-A private source backup remain.
The next necessary action is the exact new financial authorization above, followed
by the finite provider/physical acceptance, not another flash or repeated free gate.

Backend recovery: first verify no active input, generation or expert and no
Browser Lab client; back up current files/ledgers without replacing them. Use the
owned-process cmd/cwd in `final-source-deployment.json`, stop Gateway and Browser
Lab plus `scripts/manage.py stop`, and verify all six ports are absent. The
immediate previous source is `e7546bc29d9d6709776716349c1b6c1417e055ff`; switch to
that retained commit with `git switch --detach <sha>` while preserving both dirty
files, refresh `scripts/audit_agents.py`, and restore the same managed stack and
recorded Gateway/Lab commands. Compare protected/ledger hashes, runtime commit and
owned listeners. This previous release contains the documented long-idle defect;
use it only for recovery from a new regression. Do not restore a historical usage
database or clear unknown cost to roll back source. The guarded deployment helper
uses this recovery sequence on failure; it did not need rollback for `9d8d6bb`.

Firmware recovery: the exact V4 image below was actually restored and verified
after the rejected0.4.15. The retained0.4.16→V4 pair and immutable manifest passed
a fresh **files-only** identity/SHA/size check at this checkpoint. For a necessary
restore, first quiesce the owned Gateway and all voice input; allow only the one
installer to own COM3. In PLAN PowerShell use the following exact image arguments
with `tools/sophia_v4_app_install.py` and the existing project Python:

```powershell
$privateRoot = 'C:\Users\PLAN\gobot\HOST-INTEGRATOR-private'
$restoreArgs = @(
  '--current-image', "$privateRoot\sophia-unified-v4-0.4.16.bin",
  '--current-sha', 'c6a50457a7aeec8ade964c4fb83781a6e7610ad9558343a7f72d595a40e41102',
  '--target-image', "$privateRoot\preflight-20261119T012523Z\recovery\sophia_rc1_aggressive_telemetry_v4_20261117.bin",
  '--target-sha', '254793df0426fecdfafbe5047674aef896568c236dd58330b6e4a47ff9c311a2',
  '--expected-current-version', '0.4.16-dev-sophia-unified-v4',
  '--manifest', "$privateRoot\sophia-unified-v4-0.4.16-manifest.json",
  '--report-dir', "$privateRoot\restore-v416-to-v4",
  '--attempt-id', 'restore-v416-to-v4', '--port', 'COM3'
)
& 'C:\Users\PLAN\gobot\GoBotHome\.venv\Scripts\python.exe' -X utf8 `
  'C:\Users\PLAN\gobot\GoBotHome\tools\sophia_v4_app_install.py' @restoreArgs
```

Without `--execute` this performs the UART/current-ROM/layout preflight. After a
successful preflight, the same invocation with `--execute` permits one verified
app-only write at0x20000 and post-boot checks; it never writes NVS, bootloader,
partitions or OTA selection. An existing attempt marker or unknown current image
is a stop condition, not permission to retry. Restore the owned Gateway afterward;
its legacy handler remains available for V4. No new flash was done during this
checkpoint, and a fresh0.4.16→V4 write is not claimed to have been rehearsed.

---

The dated checkpoint notes below are historical. Their installed-version labels
are superseded by the HOST-INTEGRATOR checkpoint above.

## Installed guided calibration — 2026-11-15

Physical Spotpear now runs **0.4.12-dev-guided-calibration-1**, app SHA
`1acb944df377c6da4ac53b013997d9ac548e01cba6bdadece4267f7c502c5c6a`,3037584bytes.
Fresh full private snapshot, exact enrolled identity, app-only write/readback and
NVS/boot/inactive/assets preservation verified. WiFi/enrolled1,phase0,upload0.
Native reference parity1625,max_delta0. Raw USB READY/status verified:state0,
samples0,guided0; no recording armed. Two host C++ checks passed.
This installation repairs calibration; it does NOT fix/qualify human wake yet.
Brain runtime remains9c317bca47b78f91854cd0a209a446bf574ca53b, no deployment.
Rollback: `data/hardware/venv/Scripts/python.exe firmware/spotpear_bringup.py guided-calibration-rollback`
uses the guarded exact0.4.11 image and preserves enrollment. Physical new LCD/touch
and fresh guided human calibration still need Owner participation/consent.

## Wake checkpoint 2026-11-15

All public training jobs finished and FAILED acceptance; see
firmware/spotpear/microwake/continuous-correction-results.json. No candidate installed.
Two private PLAN-only adaptations train on two field questions, hold out the third,
and both miss that third question. Original raw/model deletion deadlines unchanged.
Licensed public human negatives: LibriSpeech dev-clean, CC BY4.0, 32 TRAIN/8 heldout
speakers. No Owner audio/features/personal weights uploaded.

CORRECTION: measured offline/stream alignment is ONE frame. Original mining
end=i+4 restored; earlier claim of an endpoint bug is incorrect. Early continuous
and balanced zero-alignment experiments were rejected, not runtime acceptance.

Guided0.4.12 built with unchanged public4ffc, distinct screen repetition counters,
USB readiness handshake, and repaired timeout: late touch no longer expires an
already-started capture. Default recording/wake route OFF. No new recording armed.
Both question calls and one isolated call per stress remain held out. Prompt timing
is not verified speech labeling. Actual install evidence: guided-calibration-build.json.

149 free Python wake tests passed (2459 deselected). No new paid calls, no budget
renewal, no Brain runtime deployment. B starts spent, C ledger/reserve preserved.
Human GoBot/Gabot wake remains NOT ACCEPTED. Older running-job notes superseded.


## Full model evaluated; continuous correction —2026-11-15

The r2 public job COMPLETED generation,10000-step training and native-reference
streaming evaluation.51k positive/10k negative source clips plus40 held-out Gabot
clips exist; no private data uploaded. Model0dc97077 was REJECTED:75/75 ordinary
positives for both held-out voices,134/112 false events on498 negatives each;
Gabot17/20 and16/20. It is not installed or production-qualified.

A controlled float-window vs native INT8 diagnostic on public speech found false
high scores in both paths (144/134 negative windows above0.9,1425 negative windows;
mean output difference0.033 overall). Export/native arithmetic is not sufficient
to explain these false decisions; no ESP kernel change or threshold workaround.

Implemented public-only continuous negative correction, fixed a one-frame mining
endpoint error (consumed3 frames means end=start+3), included quiet/unmodified
speech. One1610-window/3000-step correction09ec4abd completed:70/75 and65/75,
false events3/9 on498 negatives, Gabot8/20 and12/20. REJECTED, not installed.

One explicit balanced correction is RUNNING in
`gobot-wake-balanced-20261115.service`: same public base weights, complete10k
TRAIN-negative scan, capped20k hard windows, dedicated balanced Gabot positives,
3000 steps, mandatory held-out ordinary/alias evaluation. Alias feature indices
are recovered from the exact original seeded source schedule, not guessed from
transcripts or held-out examples. No held-out speech is used for gradient updates.
Network OFF,2CPU/4GiB/2h, no retry/paid call/flash. New unit is not a finished result.
102 focused free checks passed before the extra schedule test; that test also
passed in its7-test correction-scope suite. Current board remains0.4.11 and
all3 B starts remain spent. Existing source expiry and C ledger/reserve retained.


## Full corpus resumed; explicit Gabot variants added — 2026-11-15

Owner requested working wake on both «Гобот» and «Габот». No qualified new model
is available yet; physical USB still confirms0.4.11-dev-ref-parity-1, Wi-Fi1,
enrolled1,idle,scanner1,wake_words0,upload0. No flash or paid call performed.

The first full corpus job STOPPED at46,032 completed sources, before training.
Diagnosis reproduced the exact failure: public negative fragment «Гоу» from Anna
had3160 samples/peak7315: audible but40 samples (2.5ms) below the blanket3200
minimum. Fixed processing: only audible negative fragments >=1600 samples may be
zero-padded to3200; original speech unchanged. Short positives, silence and invalid
clips remain rejected. Added regression test. Existing source PCM/journals stay
hash-verified; no dataset reset or hidden retry. Quality adjustment is recorded.

Started ONE explicit corrected offline job `gobot-wake-full-reference-r2-20261115`
with the same2CPU/4GiB/12h/network-disabled limits, isolated r2 code/log, no retry
or flash. At19:58:03Z it had resumed to46,100/60,000 base clips. Denis/Dmitri have
12,000 distinct hashes each; eSpeak10,865/12,000 (recordings are not claimed to be
independent voices). After base completion, isolated alias_corpus adds1000 TRAIN
clips for «Га́бот/Габо́т» (both accents,5 existing voices), plus40 held-out alias
clips from Aleksandr/Elena. Original five GoBot variants/plans remain unchanged.
Base audio is verified/hardlinked without modification. Extended totals51,000
positives/10,000 negatives;102,000 feature windows,10000-step training. Held-out
alias evaluation is REQUIRED before candidate_passed; threshold/window unchanged.
No human recognition, synthetic recall, firmware build or installation is yet
claimed for this unfinished run. No raw recording/consent extension/paid grant.
96 focused free tests passed. All3 B starts spent; Brain/C ledgers unchanged.


## Wake correction and full-scale offline training — 2026-11-15

Physical board remains **0.4.11-dev-ref-parity-1**. Fresh USB status confirms
Wi-Fi/enrollment, idle, local wake scanner running, wake_words=0, upload=0.
No flash, recording, Brain deployment, paid call or admission renewal this stage.
Human no-touch wake is still **NOT_ACCEPTED**; touch remains the fallback.

Completed one bounded PLAN-only correction using the old encrypted sample and
128 mined public TRAIN negatives. Fresh30s field questions stayed held out.
Native-reference held-out result did NOT improve: Aleksandr11/15 positives,
19 false events/198 negatives; Elena12/15,21 false events/198. Prior private
baseline was11/15,20 and12/15,13. Candidate REJECTED, never flashed or uploaded.
A complete-word DTW guard experiment also failed separation (0 leave-one-TRAIN-
voice-out recall at its no-false-event cutoff on128 synthetic negatives); it is
not integrated into firmware. These are synthetic events, not household rates.

Reference review identified an important scale gap: tens of thousands of
augmented feature windows from a few hundred original clips are NOT the
reference's50,000 synthesized source recordings. Implemented a full public-only
corpus generator:50,000 positive and10,000 negative PCM clips across the existing
five TRAIN voices; both stress patterns, prosody variation, confusables/partials.
No new paid TTS, external API, voice download or Owner data on the build server.
Actual per-voice audio uniqueness is recorded; these are still only five synthetic
voices, not50,000 independent speakers. Held-out Aleksandr/Elena remain excluded.

One bounded job `gobot-wake-full-reference-20261115.service` is RUNNING on the
existing build server. At17:17:19Z:900/60,000 source clips generated; model not
trained/exported yet. No result or acceptance is implied by this snapshot.
Network namespace disabled, CPU<=2 cores, RAM<=4GiB, nice10, whole-job<=12h;
generation<=6h/12GiB and>=1GiB free disk. No retry or automatic installation.
After generation:100,000 augmented windows (all50,000 positive sources exactly
once; negative sources cycled), lazy PCM loading, full MixedNet10000 steps,
reference positive/negative weights1.5/1, fixed cutoff231/window10 and native-
reference held-out evaluation. Outputs stay isolated from earlier runs.

93 focused free tests passed; retention test rerun9/9 after adding deletion of
the private mined-selection artifact at the unchanged original sample deadline.
No new consent, source expiry extension or use of new field questions for training.
All3 B starts remain spent; C unknown-final reserve/ledger unchanged.
Brain runtime stays9c317bca47b78f91854cd0a209a446bf574ca53b. A safe firmware update
awaits a qualified PUBLIC model, native fixture/build and hardware checks.
Stop the free job with `systemctl stop gobot-wake-full-reference-20261115.service`;
this does not change installed firmware or financial ledgers.


## New field sample received and analysed — 2026-11-15

Owner separately approved ONE NEW <=30s raw field-failure sample and confirmed
completion. Two preparation windows ended without capture; only the later window
received physical START and full30s pre-AFE mono16k PCM. Sequence/chunk/final CRC
verified, DPAPI encrypted on PLAN, deletion task READY within original23h deadline.
Consent is now CONSUMED. Collector closed/cancelled; board returned idle/scan1/
upload0 on unchanged0.4.11. No new paid call, training or firmware deployment.

Local reference-kernel replay compared the installed public model, both rejected
public word-anchor candidates and prior private candidates. Installed model misses
one prescribed question; some private candidates detect all3 in replay but retain
previous false-event failures on other voices and are NOT deployed/accepted.
A conservative private candidate misses the new examples, exposing generalization
limits. Local CPU-only Whisper was used for timing HYPOTHESES; no transcript was
saved or uploaded, raw/features/weights stayed on PLAN. All3 field questions remain
held out; unknown trailing speech excluded from provisional negative labels.

One-factor diagnostic gain0.5/2 comparisons on old and new recordings did not fix
the installed model's missed question. No hardware microphone-gain or threshold
change. Added bounded gain/private-candidate evaluation options with explicit
provenance, preserving old reports;97 focused free checks passed. Timing and
private classifier identifiers are NOT published. Existing sample expiry and B/C
ledgers unchanged. Human wake-to-Brain remains NOT_ACCEPTED. Earlier pending
recording/armed-window statements below are historical.


## Latest checkpoint — 2026-11-15: hardware computation verified; wake NOT_ACCEPTED

Installed0.4.11-dev-ref-parity-1 remains unchanged. Native/reference outputs match
1625/1625 EXACTLY; detector scans locally, no standby upload, production/Owner
wake routing OFF. Touch/UI/audio code retained; no new physical UI/touch acceptance
claimed. Neutral conversation-denial message installed; short B refusal codes
are source-only, Brain runtime9c317bc unchanged. All3 B starts spent,0 active/
pending hangups; no new developer paid call or quota reset. C reserve preserved.

Two finite public CPU training runs completed and were REJECTED (not flashed):
word-end anchored model05f85f1f:73/75 and64/75 held-out positives,68/78 negative
events on498 negatives per voice; one corrective run with967 TRAIN-only hard
windows produced02ecb34a:26/75 and42/75,1/5 negative events. Fixed cutoff231,
window10,host BUILTIN_REF. These are synthetic mixed streams, not household rates.
See word-anchor-results.json. No threshold sweep, automatic search, training or
capture left running. No raw/derived personal data left PLAN.94 focused free
checks passed; no additional model installed merely to show progress.

Exhaustive quantization probe: native integer conversion and host float32/64
conversion agree for all65536 frontend uint16 values. Desktop-vs-reference kernel
differences do NOT explain the stored-recording result: all3 question episodes
remain detected using reference kernels, including after120s repeated background.
This narrows the investigation but does not prove live microphone equivalence.

Owner was asked for ONE NEW <=30s explicit raw USB field-failure sample, DPAPI/
PLAN-only, deletion within24h, no cloud/API. Consent and readiness are PENDING;
no collector/arm/task/sample created. Earlier recording consents remain consumed,
original expiry deadlines unchanged. Collector protocol field_failed_wake_recheck
is prepared with30s cap and pre-arm consent checks. New data is requested because
stored replay succeeds where the current live no-touch trial fails; no guaranteed
acoustic fix is claimed. Paid trial remains disabled by exhausted allowance.


## Installed0.4.11 — native reference parity EXACT, wake still unaccepted

Spotpear now physically runs0.4.11-dev-ref-parity-1, app2695a0b436e9db3e04e8f67fa1b2718a34232e4c4531f965c2e5dc137df7cbe5,
3036288 bytes. Guarded app-only install/readback and actual boot verified;
NVS/boot/inactive slot/assets preserved, RF recalibrationFalse. Public4ffc model
and ESP-NN kernels are UNCHANGED. No personal weights/audio or provider admission.

Native fixture result:1625/1625 outputs EXACTLY equal host BUILTIN_REF,
max_delta0,different0,verified1. State1,local scan running,0 drops/errors/upload.
Preceding0.4.10 compared with desktop optimized kernels:delta17/different59;
HOST reference-vs-optimized produces the SAME difference. This was NOT proof of
an ESP32 runtime defect. An ESP-NN-disabled experiment was stopped before build
completion and never flashed; no SDK/esp-sr/vendor-source change. Production
route and Owner trial remain OFF. Human wake acceptance remains FAILED.

PLAN-only replay with native-reference kernels still detects3 stored question
episodes; adding120s of REPEATED initial background leaves those events unchanged.
That synthetic conditioning probe is not120s household observation, new recording
or human acceptance. Original sample/model deletion deadline unchanged.

Source correction underway: word-end anchored training uses isolated-name seeds
and immediate following negative speech, rather than labelling the end of a whole
question prefix. One public-only bounded CPU job:8192 windows/1000 steps,2 cores,
4GiB/1800s maximum; no automatic search/retries/providers. Results PENDING.
30 focused free checks passed after anchoring/native-scope changes. All3 B starts
remain spent, no new paid call/ledger reset. Brain runtime remains9c317bc; distinct
inactive/exhausted B reason fix exists in SOURCE only, not deployed. Firmware now
accepts64-character reasons and uses neutral conversation denial text.


## Local recheck and native parity candidate — 2026-11-15

Owner confirmed zero visible wake responses in the free no-touch recheck.50s
numeric-only USB trace: detector continuously processed audio, no errors/drops,
hits stayed4; no capture/upload/provider session. Acoustic acceptance FAILED.
All3 manual B starts are now spent; third ended user_stop after9993.32ms, no
response.0 pending hangups/active; response estimate remains$0.02600972 excluding
transcription. No grant/ledger reset or new paid calls.

Prepared0.4.10-dev-native-parity-1, not yet installed at this source checkpoint.
It compares1625 fixed PUBLIC synthetic INT8 inputs with host outputs, reports
max delta/different outputs, rejects parity error>3 and resets state afterwards.
Bounded diagnostic yields to watchdog; no personal data, production wake or
Owner trial compiled. Existing touch/audio/Brain retained. It does NOT establish
microphone accuracy. App e191f3ed5d4724c853f35b55897839ee47c22ba74f4016fc1e11c8528a367c59,
3036304 bytes, pinned IDF build and image integrity verified.32 focused free
checks passed. Guarded app-only install/rollback actions prepared.

Also corrected source-level refusal diagnostics: B inactive and exhausted reasons
are distinct, firmware accepts64-character reasons and no longer labels all
refusals Live. Brain fix is NOT deployed; runtime still9c317bc. Firmware parity
candidate has the neutral denial text. Physical native parity result PENDING.


## Owner acoustic result — 2026-11-15: wake acceptance FAILED

Owner explicitly reports: wake without touching does not work. Do NOT count the
successful subsequent voice dialogue as wake acceptance. USB CANCEL acknowledged;
local trial now inactive,test_left0,upload0,local scan running. No automatic rearm.
During the window model hits rose1->2 and one local trial claim was consumed.
Activation counter rose1->3; that counter includes ALL sources, not only touch,
so it cannot independently identify the successful conversation's trigger.

B ledger contains2 starts: first ended followup_timeout with no accepted input or
response; second delivered multiple responses with playback ACKs and followup
rearming, then closed observed_token_limit.0 pending hangups,0 active sessions,
1 manual start remains under the approved original24h expiry. Response estimate
$0.02600972 excludes separately billed transcription and is NOT a final invoice.
No paid retry was initiated by developer. Do not reset/refund uncertain usage.

Model recall and/or wake-to-question handoff remain unresolved; current telemetry
does not prove which one caused this field failure. Firmware stays0.4.9, production
wake OFF; touch remains usable. No new audio recording consent or capture.


## Live Owner wake trial — 2026-11-15

Owner explicitly approved3 manual B sessions x60s,8 responses x512 output tokens,
gpt-realtime-2.1-mini/marin with gpt-transcribe, estimated$1 allowance/24h,
no CLI/Luna/Image or automatic paid retries; absolute invoice cap not guaranteed.
Separate voice-ab-b-wake policy enabled and mounted after idle checks and WAL-aware
backups. Old ledgers and C unknown-final reserve preserved. Runtime now
9c317bca47b78f91854cd0a209a446bf574ca53b; firmware remains0.4.9.
Free readiness confirmed3 sessions remaining,0 active,0 pending hangups,0 new
reservations/usage before Owner trial.11 focused budget/weather checks passed.
No developer provider session opened.

USB COM3 restored. Board was muted; explicit unmute restarted local scanning.
First arm correctly refused before detector warmup; after warmup it acknowledged
armed1,left3,production_qualified0. This is a single600-second local trial window,
not production qualification. Owner instructed to say name+weather question without
touch. Physical outcome and actual Brain/playback acceptance are PENDING.
Pre-install/unarmed/pending-budget checkpoints below are historical.


## Current board checkpoint — 0.4.9 installed, Owner trial unarmed

Spotpear physically runs0.4.9-dev-owner-wake-test-1, public app SHA256
579cb7bb4ebea28d5289fce226f955033bb20d1ac2c5c0d88d23034827bb1199.
Guarded USB write/readback and boot version verified. Factory/recovery backups,
NVS configuration, boot/OTA metadata, inactive slot and assets preserved; no RF
record changed this time. Full model initializes: parity1987024791,12858 feature
frames/4286 invocations, max observed feed6570us,0 underruns/drops/errors. This
numeric snapshot is not human acoustic acceptance or a household false-wake rate.
Board confirms Wi-Fi1,enrolled1,idle,local scan1,upload0,production route0,
owner_test0,test_left0. Cancel console command acknowledged; no arm was sent.

The new firmware contains2s local pre-roll, the existing12s startup bound and
an explicitly UNARMED3-attempt/600s trial. Same interface/touch/audio/Brain retained;
physical human wake, new touch/LCD reacceptance and a real voice answer are still
UNVERIFIED. Public candidate detects the3 complete question phrases in the
existing recording; separate name-only activation remains unreliable. It is not
an accepted universal wake model. Personally calibrated models stay on PLAN and
expire with the sample; none was flashed/published/exported. No new recording.

Owner's additional3x60s B allowance is pending. New policy/ledger remains DISABLED,
not mounted,0 starts; original8 starts remain spent. Brain runtime stays8661454,
phone A/B/C and C unknown-final reserve unchanged.0 paid developer calls.67 focused
free Python checks and native C++ trial-window checks passed. No training or
capture job is left running. The prepared firmware rollback returns0.4.8; then
reference-local-rollback can restore0.4.6. These rollback paths were prepared,
not physically exercised in this checkpoint.

## Historical pre-install checkpoint — 2026-11-14 (superseded above)

PUBLIC0.4.9-dev-owner-wake-test-1 is BUILT and ESP image-verified, not yet flashed:
2839312 bytes, app SHA256579cb7bb4ebea28d5289fce226f955033bb20d1ac2c5c0d88d23034827bb1199.
It uses the PUBLIC variant-curriculum model, NOT personally calibrated weights.
Production qualification stays OFF. Trial is UNARMED at boot; explicit local
operator arm allows at most3 activation attempts within600 seconds, independent
server budget/ACL still mandatory. Duplicate arm cannot refill spent attempts.
Two-second local prefix protects the beginning of a question during delayed
recognition/setup;12s total startup buffer and overflow cancellation remain.
Native trial-window host test and67 focused Python checks pass.

The PUBLIC expanded corpus/model is complete:375 positive/2490 negative training
clips across5 voices,75/498 each for heldout Aleksandr/Elena. Initial expanded
run:72/75 recall each,24/36 mixed-stream negative events;45 events in30min synthetic
negative stream. A bounded1000-step curriculum reuses verified negatives, adds
existing first/second/separated/diphthong name variants and698 TRAIN-only hard
negative windows. Result46/75 and57/75,2/5 mixed-stream events,3 events in30min
synthetic negatives. These are FAILED universal-acceptance results, not a
household false-wake rate. Public candidate detects all3 existing recorded
question episodes, while isolated-name activation remains unreliable.

Personal calibration improved all10 recorded isolated names and3 question
episodes after sustained-posterior labels, but false detections on other voices
remain excessive. It is NOT deployed. Full-word positive preprocessing now keeps
quiet consonants; long continuous windows cannot front-crop names or include
heldouts. Raw/model expiry remains unchanged. No raw/features/personal weights
left PLAN. A fixed two-neural-model consensus probe also failed; no parallel
native detector was added. No automatic model search remains running.

Existing B allowance is exhausted:8 starts, reserved estimate$1, reported response
estimate$0.09352952 (transcription separate, invoice not confirmed). Separate3x60s
wake-test policy/ledger is prepared DISABLED and not mounted; Owner was asked for
one consolidated manual trial allowance. No paid call, ledger reset, grant renewal
or runtime deployment occurred. Installed hardware is still the0.4.8 diagnostic
below; Brain8661454 and phones A/B/C remain unchanged.

## Historical 0.4.8 diagnostic checkpoint — 2026-11-14 (superseded above)

Spotpear now runs0.4.8-dev-reference-local-1, PUBLIC diagnostic app SHA256
4d0183b326fab5f3debc5d99c31cdc496a2f1ea5e6310c5fccb6792c1dd0a1db.
This is native memory/timing validation with the acoustically FAILED public
reference model, NOT the final wake release. Wake-to-Brain remains OFF. Existing
new-interface/touch code and voice transport remain; phone/Brain not redeployed.

Guarded USB installation completed: enrolled MAC/16MiB/security checked, fresh
full private snapshot, three factory/recovery copies verified; only ota_0 written
and readback-verified. NVS configuration, boot/OTA metadata, inactive app and
shared assets preserved; only permitted RF calibration refreshed. Actual board
status confirms0.4.8,Wi-Fi1,enrolled1,idle,upload0. Full64x4 INT8 model initializes,
frontend parity1987024791,4882 feature frames/1627 invocations, max observed feed
7649us,0 underruns/drops/errors. This is a bounded native snapshot, not a human
false-wake rate or guaranteed inference latency. No new recording or paid call.
Physical LCD/human-touch/new wake/Brain conversation have NOT been reaccepted.

Rollback: existing guarded `reference-local-rollback` returns the exact0.4.6 app,
with the same identity/backup/NVS/inactive/assets checks; no OTA/NVS erase.
The expanded PUBLIC corpus is complete (2865 training +1146 heldout clips).
One finite50k-window/10k-step CPU training job is in progress; no failed detector
is admitted to provider sessions.57 focused Python checks passed.

## Wake correction / expanded utterances — 2026-11-14

Voice-first product remains NOT_ACCEPTED. Installed0.4.6, working touch and
Brain8661454 are unchanged; no new recording, paid call, quota renewal or wake
admission. Original DPAPI sample/model expiry remains unchanged.

Completed full64x4 MixedNet/204-frame public run: trained checkpoint1000 selected
from10,000 steps. Strict fixed-policy streaming regression: Aleksandr9/15 positives
and1 event on198 negative clips; Elena13/15 and7 events on198 negatives. FAILED;
see `firmware/spotpear/microwake/reference-result.json`. The earlier pooled run
incorrectly selected untrained initialization; export selection is now fixed and
covered by tests. Float offline/streaming parity across1521 frames matches at
one-frame alignment offset (max error1.14e-6); no unexplained transport conversion
failure was found. This does not certify INT8 accuracy or physical performance.

PLAN-only personal calibration can detect all3 recorded question episodes, but
its mixed-speaker regressions still produce excessive false events. It is NOT
installed/accepted. Exact event traces, audio and personal model hashes remain
private. Longer training contexts now exclude held-out audio BEFORE adaptive
frontend state as well as excluding overlapping windows. Unknown final speech
remains unlabelled, never a positive training example. Immediate following speech
augmentation preserves the full name; negative mining uses only declared-negative
intervals. These are provisional/reused labels, not independent human trials.

Expanded PUBLIC TTS corpus preparation is active:5 training voices (Denis,
Dmitri,espeak-ru,Anna,RHVoice Irina),375 name/name-plus-question clips and2490
negative clips; Aleksandr/Elena are generated separately for validation/test.
This is new utterance diversity, not merely renaming augmented windows as voices.
All synthesis is existing local CPU software, offline, finite resource limits.
RHVoice Irina uses the packaged generic LGPL inventory; unreviewed Piper Irina,
NC/ND voice models and the NC/20ms HF feature set are not imported. The full50,000-window/10,000-step expanded profile is training;
held-out validation is improving, but model acceptance is still pending. No household audio goes to the build host.

PUBLIC0.4.8 reference template BUILT,2838576 bytes,
SHA2567e7de64de9cc154e515f2dbcbde5add046273e095959c428285deb5638fe0aa5.
ESP image/checksum/hash checked;10-score smoothing,68-call warmup,SplitV,
512KiB arena +16KiB variable arena, accurate local-scan/warm readiness,1s prefix/12s bounded buffer.
The template contains an unqualified public placeholder and is NOT flashed. A
separate exact public-model native-memory/latency diagnostic is prepared, routeOFF
and explicitly acoustically failed; it cannot open Brain/provider sessions. USB temporarily returned Windows error31; a later bounded status read succeeded:
0.4.6,Wi-Fi1,enrolled1,idle,upload0. No write/reset or further recording arm occurred.

57 focused free Python checks and28 board-adapter checks pass (3 overlap).
Native probability-window test passed. Separate finite wake-test admission remains
source-only/DISABLED; original B/C ledgers and unknown C reserve stay intact.

## Wake correction in progress — 2026-11-14, source checkpoint

Owner explicitly requested completion of local «ГоБот, вопрос» using the existing
recording. Installed firmware0.4.6 and Brain8661454 remain unchanged, no new
recording, paid API, quota renewal or wake admission. Existing raw/model expiry
deadlines are preserved. All human analysis/training/weights remain on PLAN.

Confirmed training bug: positive augmentation cropped the START of long/slowed
words. On512 deterministic owner-positive augmentations,428 exceeded the old
75-frame window; up to771ms could be discarded. `augmentation.fit_positive`
now retains both word boundaries and time-fits oversized examples. Context120
is supported with40-invocation warmup in evaluation and prepared firmware.
Original4-voice replay now verifies every PCM hash:60 positives/792 negatives,
excluding Dmitri/Elena. Earlier87/174-clip replay was the reduced legacy corpus.

Private split revision2 explicitly trains only the middle question's wake prefix;
outer2 questions and isolated indices4/9 remain excluded. This is disclosed, NOT
the older claim that all3 questions are untouched. Numeric/provisional labels
remain private and are not independent human acceptance. Current corrected
models detect all3 question episodes in the existing recording, but synthetic
speaker quality remains inadequate: best tested pooled120 profile has0 events
on198 Dmitri negatives and2 on198 Elena negatives, with only3/15 and10/15
positive detections respectively. Other bounded profiles, including wider40-channel
temporal-head CNN, robust replay and a frozen encoder, remain failed candidates.
No threshold-only acceptance, template/linear replacement or failed-test removal.
One fixed hard-negative/frozen-normalization40-epoch profile is being evaluated;
not a paid service or unattended unbounded search.

Public-only0.4.7-dev-word-candidate-1 template BUILT in pinned offline IDF:
2767440 bytes, SHA2562f5d09559fdf2bc1c94f6ac3d35006c6701c1cc5938e13313dedf76e17b11a03.
It contains the original PUBLIC model padded to64KiB, never personal weights.
New runtime source preserves1s rolling prefix +12s transition buffer and cancels
overflow. Private weight substitution is performed ONLY in PLAN RAM; real ESP
image segment layout, XOR checksum and appended SHA256 verified independently
with esptool. The test private image was zeroed, not stored/flashed. This is not
actual S3 inference of learned weights, physical wake, or real Brain acceptance.
Wake route remains OFF.47 focused free tests passed at this checkpoint.
Encrypted immutable candidates now share the original sample expiry/cleanup;
no more retraining merely to recover an overwritten model.

## Exact pre-AFE human sample received — 2026-11-14

Owner reported readiness, initiated a physical touch and confirmed completion.
The installed0.4.6 captured the FULL50.0s mono16k PCM before AFE/Opus. USB nonce,
sequence, byte-count and chunk/final CRC passed; encrypted WAV on PLAN only,
deletion task verified before arm, original23h expiry unchanged. Touch counter
increased once without increasing Brain activations. Collector closed, board
idle/upload0, Wi-Fi/enrollment/volume100 preserved. The NEW50s consent is consumed;
no automatic repeat or further capture is armed. Two older processed-audio
samples keep their original deletion deadlines. No raw/features/personal weights
sent to the build host, GitHub, cloud STT or memory;0 paid calls.

Installed synthetic-only model emits0 events on this exact sample at cutoff250.
Signal clipping is about1.45%; do not assume it is solely an acoustic/model fault
or silently change the working conversation mic gain (source default30dB).
Local-only Whisper timing remains a hypothesis, not independent labels. Private
explicit interval plans replace loudest-peak auto-labelling;8 utterances used,
fixed2 isolated holdouts and all question phrases excluded from training.
Fixed12-epoch/2-thread calibration profiles and instrumented reproductions are
under investigation. Candidate weights remain encrypted with the SAME deletion
deadline and are NOT installed. Product wake remains NOT_ACCEPTED/OFF.

Bounded checkpoint: two feature-replay profiles and a complete-negative-block
correction, each12 fixed epochs, plus instrumented deterministic reproductions;
no grid/automatic retry loop. Explicit continuous negative coverage removes the
observed events from the reviewed confusable/quiet block in this reused sample,
but the final unlabelled utterance still triggers. Owner does not recall a final
wake call, so that event is NOT credited as a confirmed positive and the unknown
tail is excluded from training. Cold artificial-zero padding is explicitly tagged
in conversion probes; it must not be called natural room silence.

Offline/nonstream, floating streaming and INT8 streaming peaks agree closely on
the examined probes; no decisive conversion defect was demonstrated. This is not
complete numerical/runtime equivalence. Latest candidate still FAILS:3 events on
87 Dmitri synthetic negatives/189.93s (training regression);15/15 positives but69
false events on198 Elena negatives over616.89s (pre-existing synthetic regression,
not human acceptance). Retain failed checks, do not install or open wake sessions,
do not repair acceptance by threshold selection. No training remains active.
Next work is broader original-corpus replay/hard-negative data and independent
validation; another human recording is not requested at this checkpoint.

31 free framing/retention/provenance/calibration/continuous-window checks PASS,
in addition to the prior native C++ capture test. Holdout/negative crossover is
rejected. Offline vs streaming and float vs INT8 diagnostics distinguish training
failures from conversion failures; small reused clips are NOT an acoustic recall
or false-wake rate. Brain8661454/gateway/financial ledgers unchanged, B allowance
not renewed. No further firmware flash in this recording checkpoint.

## Wake input-domain audit supersedes sample claims below — 2026-11-14

Second authorized sample received:35.0s, Owner explicitly corrected the final
controls to FOUR wake calls. Both recording permissions are consumed. Source
audit found that BOTH samples used conversation AFE output and Opus encoding;
idle microWakeWord actually receives mono16k PCM BEFORE AFE/Opus. The earlier
fine-tune and event counts below are processed-audio pilots, NOT exact device
wake evidence. Adaptation stopped; no human recall/false-positive acceptance.
Personal audio/model remain DPAPI on PLAN with their original deletion deadlines;
no human data sent to the build host/GitHub/cloud STT. Normal B remains restored.

Added a separate, default-OFF lossless pre-AFE USB candidate, on a COPY of0.4.5.
One explicit arm + physical tap,15..60s fixed PSRAM capture, no second I2S reader,
no network session. Stop cancels; missing input, timeout, sequence/CRC mismatch,
truncation or duration overflow fail closed. Capture RAM expires and is zeroed;
USB export has a20s bound. Host accepts only complete PCM, encrypts with DPAPI
and registers deletion before arm. No generic UART audio log or standby upload.
Existing touch/Brain path and wake admission OFF are retained. Candidate now
INSTALLED under separate Owner consent. The first new50s USB armed window
expired WITHOUT physical touch (board counter0), STARTED event or audio file;
collector cancelled and idle/upload0 verified. That NEW one-sample consent is
unused; wait for Owner presence before re-arming. Source/gate/USB checks run
without paid calls.
Training and wake admission now reject unknown/post-AFE input-domain evidence.
Candidate0.4.6-dev-raw-wake-1 BUILT in pinned offline IDF container:2722208 bytes,
SHA256 bcd36192abc7583f770f641400a28235740d6656403dce6ef8a0f85a0240c41b.
Original synthetic-only model SHA unchanged.21 Python tests + native C++ capture
state/expiry/zeroization/missed-block test PASS. This is NOT physical USB proof.
Diagnostic PSRAM is released after zeroization. USB driver initialized only on
explicit arm, existing console then shares that driver; physical check pending.

Installed firmware now0.4.6-dev-raw-wake-1, app-only write/readback verified;
fresh full16MiB private backup saved, NVS logical configuration/boot/OTA metadata/
inactive slot/assets unchanged, no RF recalibration. USB boot status confirms
wifi=1,enrolled=1,muted=0,phase=0,upload=0,volume100,parity1987024791,routed=0.
USB arm acknowledgement and post-cancel console/status work with the shared
driver. Physical LCD/touch/complete raw recording still need observation. Brain8661454
unchanged; no quota renewal or paid provider trial. Exact rollback: guarded
`firmware/spotpear_bringup.py raw-wake-rollback` writes only retained0.4.5 app,
with identity/fresh backup/current image/non-app-region checks. Wake-to-Brain
remains NOT_ACCEPTED; no synthetic result substitutes for human acceptance.

## First consented human wake sample received and analysed — 2026-11-14

Owner was present, initiated the one authorized local sample by touch and
confirmed following the pronunciation/phrase instructions.49.92s captured via
authenticated board TLS/fake backend, encrypted Windows DPAPI on PLAN. Exact-file
deletion was registered before capture at23h; encrypted personal model now shares
that deadline. Normal B restored in finally; no raw speech/features/derived model
sent to build host, GitHub, cloud STT or memory. No paid API/CLI call or flash.
Original B admission remains exhausted; firmware0.4.5/Brain8661454 unchanged.

Local native frontend parity98/1987024791 PASS. Signal sufficient, clipping below
0.001%. Baseline streaming detector emitted9 events over the sample,model6 emitted5,
model7 emitted4. These are event counts, NOT independently verified human recall:
they include misses/possible false events and the protocol is not time-labelled.
Existing offline Whisper small was used only on PLAN for approximate timing;
its recognition is explicitly a hypothesis and no spoken text was published.

Implemented a bounded PLAN-only full microWakeWord neural fine-tune: existing
existing synthetic-only model3 weights hash verified,8 isolated owner utterances used for gradient
updates,2 isolated utterances and question phrases excluded. Energy-based timing
is approximate; repeated evaluation means this is NOT an unbiased final test.
Private project Python3.13/TensorFlow2.21 runtime,2 CPU threads,12 fixed epochs.
Two profiles evaluated, including balanced replay of18 licensed synthetic positives
and174 Denis/Dmitri negative clips plus ordinary owner speech32..44s. Temporary
exports removed; personal TFLite stays DPAPI-encrypted and is NOT installed or
uploaded. A head-only adjustment was rejected before these full neural pilots.

The latest local model responds around the10 isolated wake utterances and the
question phrases, but retains extra events. Its synthetic Dmitri regression
(87 clips/189.93s, now INCLUDED in training, not held-out) still reports2 false
events:the public phrases "какой бот" and "погода". A cutoff-only calibration
still leaves1 false event even at255. Do NOT mark it accepted or enable paid
wake routing. Real background observation/human30-call acceptance remain missing.
No further uncontrolled training loop is running. Numeric per-sample reports
remain private, no human timing traces/voice-derived hashes in this publication.

11 product-gate/retention/path checks PASS, including deletion of the raw encrypted
sample AND the encrypted personal model. Recorder now supports explicit15..60s
duration for a future separately consented sample; the ONE prior sample consent
is consumed. A targeted35s hard-negative/control sample would require new consent;
no second recording is armed or captured automatically. Next technical step is
real confusable speech and fresh evaluation, not another touch-only product claim.
Deletion trigger refreshed to one minute after the23h expiry to avoid an early
one-shot task returning before a fractional-second deadline; still within the
original24h consent. No expiry renewal. Local dependency lock is retained under
firmware/spotpear/microwake/requirements-plan-local.txt. No active training remains.

## Voice-first product resumed — local wake remains NOT_ACCEPTED

Owner explicitly resumed completion of the real "GoBot + question" interaction;
touch remains fallback. Installed0.4.5/Brain8661454/weather repair and recovery
are preserved. No paid-model call, new quota, flash or wake routing in this step.
Current detector is local microWakeWord/TFLM with diagnostic UI only; it must not
be presented as working wake-to-Brain. Existing failed acoustic checks remain.

Implemented current-source product patch preparation (prepare_product.py): reuse
fast-start UI/audio/StartGoBotTurn and the existing12s PSRAM rolling-prefix buffer,
model-specific warmup, exact model/evaluation/ambient/human hash gates. Product
routing requires the original real-acoustic targets (30 labelled calls,>=90%,
recorded negative observation) as well as passing held-out/synthetic negatives.
The guard has positive and rejection fixtures; it is not an unconditional OFF.
No unrelated wake word, new Brain, external STT or English phonetic fallback.

Completed model6:120-frame context,25% positive training mixture,negative weight4,
same existing disjoint synthetic voices and train-only mined negatives. It FAILED:
validation2/15 hits,0 false events in587.07s at cutoff191; held-out12/15 hits and
8 false events in617.61s. NOT installed/accepted. Numeric provenance is in
firmware/spotpear/microwake/model6-result.json. The additional bounded model7
training/streaming evaluation (40 epochs,4 CPU threads,robust augmentation,
same120-frame context,balanced labels) also FAILED:validation10/15 with7 false
events/587.07s;held-out14/15 with7 false/617.61s at cutoff250. Model30336bytes,
SHA ed9fe29cb5244061213e91bd00a60fc9463c5c2b27158842d25f83e52004867d.
NOT installed; numeric provenance:model7-result.json. Both runs finished, no
unbounded training loop left running. No paid GPU/TTS/model service or household
data sent to the build host. Await real sample before further model experiments.

Owner separately approved ONE <=60s local microphone sample on PLAN, no cloud,
private retention<=24h. Implemented a50s recorder via the existing authenticated
device TLS channel and a fake backend which rejects HTTP calls; DPAPI storage,
one-use recording and exact-file deletion via Windows scheduled task at23h.
Automatic deletion tasks registered. First10-minute armed window expired with
NO touch,NO audio file; finally restored real B. Waiting for Owner's physical
availability, without asking for repeat consent. Never arm/sample at boot or
collect household audio in standby. Pending presence request supersedes the
expired recording instructions; no recording currently armed.

PLAN-only LiteRT2.3.0 +pymicro-features2.0.2 installed in a private project target,
not global Python. Native frontend parity98/1987024791 matches the S3 reference;
the existing INT8[1,3,40] model runs locally. evaluate_local_sample.py decrypts
and evaluates on PLAN only; detected segments are not labelled human ground truth.
Samples/features/voice identity are never published or sent to the build host.
11 retention/path/product-gate unit tests PASS, including actual admission of
matching passing evidence and rejection of failed/mismatched evidence. Human
wake trials0 in this step. No sample file exists; normal B restored after timeout.
No claim of fully working voice-first product: remaining blockers are model
quality, the actual human sample/series, labelled background observation and
real wake-to-Brain acceptance. B's original8 starts are exhausted; accounting
was not reset or implicitly enlarged by the renewed engineering request.

## Hardware B weather-home regression — repair deployed

Latest Owner report was reproduced in the scoped encrypted board journal:
configured home weather remains enabled/present in the enrolled device profile,
but B startup omitted the home context which C already supplies. The model also
replaced the actual question with an explanatory setup paragraph in gobot_tool;
the strict parser routed that paragraph to unavailable/verification rather than
weather. This is a product integration failure, not loss of the saved address.
No household location, transcript, provider IDs or diagnostic DB published.

B now receives the existing city-only home context via a shared scoped helper
also used by C (same data contract, no GPS/coordinates/private history). Actual
recognized weather queries take precedence over model paraphrases; pending weather
query and scoped day/place followups are preserved, unrelated topic clears the
frame. Read-only weather clarification is admitted without granting settings
writes. Incomplete temporal suffixes ask for the day rather than assume current
weather or ask the city; subsequent "tomorrow" continues that clarification.
An incomplete transcription occurred in the latest trial; this patch does NOT
claim to fix speech recognition or prove what the native audio model heard.

Free verification:6 targeted real-Brain/fake-provider cases PASS, including
startup home context/no coordinates/client isolation, model paraphrase replacement,
day followup, topic reset and incomplete-period continuation.81 native/board/Live
checks PASS before the final clarification addition;373 weather/parser/handoff
regressions PASS after it. A read of the actual bound profile confirms configured
home and city present without exposing its value. No address reset or migration.
DEPLOYED runtime86614547f2991aab7717a0af4325d8bf786aad08, guarded idle Brain/web
restart. Gatewayf4c5ab8 and firmware0.4.5 unchanged. Rollback source3ec0569;
backup run/night-train/backups/20261113T212553645140Z, additional financial WAL
backup run/hardware-a/backups/20261113T212552056250Z. Never restore financial
ledgers for code rollback. No paid automatic conversation, STT/TTS/CLI or Image
call. Latest readiness0active/0pending B. All8 original B starts are now consumed;
do not renew/refund/reset automatically. New physical paid B acceptance is blocked
by the finite admission, not the saved location. The existing A allowance and C
unknown-finalization accounting are preserved. No claim of real-model acceptance
after this patch; no new firmware or address setup required for this code fix.

## Fast-start installed and free device checks passed — 2026-11-13

Owner separately approved this specific capture-path firmware and free local
diagnostics. Installed0.4.5-dev-fast-start-1,2712800bytes, SHA256
c722c3e0654d9ecbc41d898eb1db6092183d50936090a394a4a464b7af97e764.
Enrolled MAC/flash/security/factory backups/partition geometry checked; fresh
full snapshot:data/hardware/gobot-v1/operation-1794596282531133400/before.bin.
App-only USB write at0x20000 passed esptool verify and independent chip MD5.
NVS logical configuration, boot/OTA metadata, inactive slot and shared assets
verified unchanged. This pass did not require a PHY recalibration exemption.
USB confirms exact version,Wi-Fi1,enrolled1,volume100,phase0,upload0.

Three successful FREE tests on the real board used the existing authenticated
TLS gateway with a temporary local fake backend; HTTP requests explicitly denied,
no OpenAI/CLI/Image/STT/TTS call, no raw audio saved. With2s delayed media-ready:
0samples uploaded before readiness;70064 real microphone samples received after
release, peak queued backlog2439ms. Overflow cancelled with0 received samples;
network close before readiness also cancelled with0 samples. Each returned to
idle/upload0. Capture handler logged3ms for each USB diagnostic activation.
These are NOT physical touch-to-first-sample timings or human speech-quality
proof. Physical first syllable/LCD/hold Stop and real B followup await Owner.
Two initial fixture runs exposed harness errors (HTTP client construction and
stale idle sampling); corrected before all three successful checks. Five USB
diagnostic activations total; none were claimed as physical touches.

Actual B gateway restored in finally; original gateway configuration unchanged.
Brain remains3ec0569,gateway codef4c5ab8; no provider session opened by developer,
ledger/caps unchanged. Readiness0active/0pending B,B2 starts,A1 attempt remain.
Specific approval recorded in AGENTS.md; wake routing remains OFF. Private
numeric evidence:data/hardware/gobot-v1/fast-start-free-evidence.json.
Rollback at idle:`data/hardware/venv/Scripts/python.exe firmware/spotpear_bringup.py
fast-start-rollback` (one line) restores verified0.4.4 app, preserving NVS/ledgers.
Prior candidate/permission-pending statements below are historical.

## Activation latency repair — server deployed / firmware candidate built

Owner reports2–5s after touch before speaking is allowed. Source confirms the
installed media-ready firmware waits for gateway/provider setup BEFORE enabling
voice processing. Prior B setup/settings evidence is2.48s in provider clock;
physical touch-to-capture/answer is not measured. No promise of zero network or
model latency and no paid standby session/prewarming.

B-only setup now joins and publishes the two independent loopback LiveKit peers
concurrently with structured cancellation on failure. C keeps its sequential
default. Numeric cumulative setup marks separate local relay, SDP, provider and
input readiness. Free evidence:8 real local peer/media scenarios,20 gateway/
half-duplex regressions and2 concurrency/cancellation fixtures PASS;0 paid calls.
Gateway f4c5ab8 deployed by guarded idle restart; Brain stays3ec0569, firmware
stays0.4.4-dev-voice-status-1. Additional WAL-aware backup:
run/hardware-a/backups/20261113T180441714933Z. No config/cap/ledger changes.
At latest free readiness:B2 starts,A1 attempt remain,0active/0pending B.

Isolated firmware candidate0.4.5-dev-fast-start-1 BUILT from installed0.4.4 UI:
explicit touch starts local capture before TLS/model setup; Opus packets stay
in bounded local RAM until the EXISTING access/media-ready gates authorize
upload. Startup cap7.2s, overflow cancels instead of silently dropping initial
words. Normal streaming queue stays2.4s; no second STT or whole-question recording.
State/capture are not restarted when setup completes. Local startup skips the
old120ms discard; pending packet payloads are cleared on finish/new activation.
This requires separate firmware acceptance; current installed0.4.4 remains intact.
Candidate app2712800bytes, SHA256 c722c3e0654d9ecbc41d898eb1db6092183d50936090a394a4a464b7af97e764.
Pinned offline IDF build succeeded; six-file patch reproduction matches built
source. Artifact transferred to private PLAN storage and hash verified. Guarded
app-only install/rollback commands are prepared, NOT executed. The prior specific
UI flash approval does not authorize this changed capture path; permission pending.
Physical first-syllable capture, quiet speech, Stop and buffer-overflow handling
on the device remain NOT_RUN for this candidate. Existing KWS admission unchanged.
No measured claim of instant microphone readiness or faster useful answer yet.
Server rollback:at idle restore only services/voice/{spotpear_livekit.py,
spotpear_realtime.py,gobot_device_gateway.py} from private backup/source3ec0569,
then guarded gateway_restart(); never restore financial databases. A firmware
rollback after a future approved install uses spotpear_bringup.py fast-start-rollback,
returning to the current UI-only0.4.4 app with preserved NVS and recovery.

## UI candidate installed on the enrolled Spotpear — 2026-11-13

Owner explicitly approved USB installation of this specific UI-only candidate.
Installed and USB boot-confirmed:0.4.4-dev-voice-status-1, app2712128bytes,
SHA256 ed6aff97a300169cc53852022a5ff6b08fb448d82bec4934182513e007b54866.
Actual serial status:Wi-Fi1,enrolled1,phase0,upload0,volume100. Local wake route
remains disabled. Brain/gateway runtime3ec0569 and all financial allowances are
unchanged; free readiness0active/0pending B,3 B starts and1 A attempt remain.
No paid session was opened, no conversation interrupted, no ledger restored.

Guarded install verified enrolled MAC,16MiB flash, disabled secure boot/encryption,
factory copies/partition geometry and fresh full snapshots. Final preflash copy:
data/hardware/gobot-v1/operation-1794592139526804000/before.bin; private independent
verification evidence is alongside it. Wrote only ota_0 at0x20000. Esptool verify
and independent chip MD5 confirm the app; boot/OTA metadata, inactive slot and
shared assets match. The first postcheck correctly found byte-level NVS changes:
logical comparison narrowed this to phy/cal_data RF recalibration during resets.
All31 logical records retained; configuration/enrollment/volume unchanged.
Three free NVS guard checks pass (unchanged, calibration refresh, setting rejection);
52 handoff/gateway regressions pass. No claim that NVS bytes are identical.

UI change shows actual A/B engine and Thinking separately from audio control.
Host240x240 fixtures are reviewed; physical LCD/touch/voice acceptance after this
installation awaits Owner. Previous NOT_INSTALLED statements below are historical.
Rollback at idle: `data/hardware/venv/Scripts/python.exe firmware/spotpear_bringup.py
voice-status-rollback` (one line); restores verified0.4.3 app only, preserving NVS
and ledgers. [Release and fixtures](../firmware/spotpear/voice_status/README.md).

## First real A handover: voice works, display feedback failed

Owner confirmed a long audible answer after the latest handover. The scoped
encrypted journal confirms B closed by mode_switch, real bridge:codex execution
gpt-6.1-sol/high, and streamed TTS through the existing A pipeline. One approved
A attempt was consumed; one remains. No claim of fact-checking or verification
of every acoustically spoken word. Household question/answer/IDs are not published.

Measured in the actual A server/Bridge traces: first text13.77s after A request,
first server audio15.12s, text final87.99s, audio_stop finished at approximately
103.59s after A stream start (252 chunks). Text/audio streamed before full text
completion. B provider setup/settings took2.48s in its separate session clock.
These are not a physical touch-to-useful-audio measurement or a p95. First mode
and latency claims must not be inferred from voice timbre: both engines use marin.

The installed0.4.3 fixed touch renderer overwrites/does not expose legacy
SetStatus/SetChatMessage scene labels and leaves continuous native phase at
Listening during backend work. A server-only input-end trick was rejected during
free state review: it also changes capture/timeout state and can terminate audio.
It was NOT deployed. Correct UI state must be independent of microphone control.

Server patch DEPLOYED:3ec05696fe5d048c4083f713fcd27c56a13624c4, with the owned
Brain/private web and device gateway restarted only after idle verification.
Rollback source checkpoint:9d217791528a16178f82856cc66684e15648e311;
deployment backup:run/night-train/backups/20261113T160543098092Z. Additional
WAL-aware A/original-B/extended-B/C/Realtime/Owner usage and configuration backup:
run/hardware-a/backups/20261113T160538058144Z. Rollback must never restore or
erase financial ledgers. Firmware/configuration/allowance caps unchanged.
Free readiness:0 active sessions,0 pending B hangups,B3 starts remaining,
legacy A financially authorized with1 approved attempt remaining. No paid trial
was opened. Old0.4.3 cannot display the new optional mode/phase metadata;
physical UI improvement awaits specific flash permission and LCD acceptance.

The deployed patch provides bounded engine/phase status scenes, numeric
gateway setup timestamps and active/last engine diagnostics; first actual A TTS
segment says "Экспертный режим включён" inside the existing character budget,
with no extra model call. Metrics flag that this prefix is not useful-answer TTFA.
Realtime reports now allow the actual mode_switch close reason instead of unknown.

UI-only firmware candidate0.4.4-dev-voice-status-1 BUILT, NOT INSTALLED:
app2712128bytes,SHA256 ed6aff97a300169cc53852022a5ff6b08fb448d82bec4934182513e007b54866,
34% app partition free. Pinned IDF build with network disabled/no devices mounted;
incremental recheck produced the same hash. Six-file patch reproduction matched
candidate source. Actual audio path, KWS model and wake route remain unchanged.
Host state/render checks passed; reviewed native240x240 fixtures show readable
A/B labels, Thinking and retained timer. Physical LCD acceptance NOT_RUN.
[Candidate and fixtures](../firmware/spotpear/voice_status/README.md).

Free checks:122 focused regressions +5 real loopback peer tests PASS, no paid
developer calls. Flash remains prohibited by Night Train OWNER DIRECT section5
until a new specific Owner approval. COM3 enumerates, but identity/backups must
be rechecked before any future write. Installed0.4.3 and recovery remain intact.

## Owner simplification: expert-mode keyword / abstention offer

**Deployed:**9d217791528a16178f82856cc66684e15648e311. Idle backup:
run/night-train/backups/20261113T153022821823Z. Gateway d55045d / installed
firmware0.4.3 unchanged; no quota extension, paid developer call or flash.
Existing supervisor ownership was refreshed while preserving all four workers,
then only owned Brain/web restarted. Latest physical handoff remains unconfirmed.

Owner requires ordinary mentions of "экспертный режим" in the actual user's
utterance to select A, rather than an exact command template. Native handoff now
accepts the keyword with inflection and ordinary ASR punctuation, keeping an
attached first question. This supersedes the earlier quoted/narrated-mention
exclusion for the keyword trigger; tool/model output still cannot select a mode.
An explicit negative command remains a refusal, not activation. Existing financial,
guest/privacy, executor-isolation and provider close/drain checks are unchanged.

For an unresolved substantive question, native instructions require a real
gobot_tool check; server abstention offers A when admitted. A real current "да"
confirms the mode offer; no ExpertJobs worker is created. Lack of fresh data does
not magically give A a verified source. Existing expense caps are not expanded.
144 free regressions passed, plus the new server-abstention->offer->yes->actual
handover case passed in the25-test handoff suite. No paid automatic trial.

The previous manual retry used period-separated mode/question text, exposing
the punctuation-dependent parser. It did not start A; the shared two-attempt A
grant remains unused. Five B starts were available before that retry; its manual
activation reduced the remaining B count to4. No active paid call was interrupted.
Current deployment/usage checkpoint follows; earlier exact-template instructions
and "no quoted mention" checks are historical, not the new Owner behavior.

## Natural A request / one-utterance handover repair

**Deployed:** Brain cbdb0318c57447a57b42678ddcb5ada1695ab758; gateway d55045d,
firmware0.4.3 unchanged.65 mode/handoff/board +87 native/gateway/expert free
checks passed (152 total). Backup:run/night-train/backups/20261113T152059114968Z.
Before the latest manual retry:original B5 remaining,A2 remaining,0 active/0 pending hangups,
handoff financially_authorized=true. Existing expiryNov14 12:14 Sao Paulo unchanged.
No paid test/retry performed by developer. Owner invited to explicitly request
expert mode AND its question in one utterance; physical acceptance remains pending.

Latest Owner manual trial did not enter A. Journal shows the direct natural
request "Ты можешь включить экспертный режим?" arrived at57.40s but the strict
mode parser did not accept the conversational wrapper. B then hit its60s limit;
there was no mode-switch event or A executor. This is a parser/UX failure, not
evidence that CLI failed. A's2 approved attempts remain unused; original B5
starts remain at this check. No budget reset/extension or automatic paid retry.

Source now accepts exact natural requests ("ты можешь включить", "можешь
включить", "переведи меня") without matching quoted/narrated mentions. Explicit
"Экспертный режим: <question>" supplies the first A question in ONE utterance,
so a manual comparison need not spend most of B's minute hearing its answer.
The same original A stream and native close/drain/admission checks are reused.
65 free mode/handoff/board regressions passed; deployment follows. No new STT,
model, firmware or financial allowance.

## Owner approved B->A hardware package (2026-11-13)

**APPLIED:** board-bound A enabled until2026-11-14 12:14 America/Sao_Paulo.
At activation:2 A attempts remaining,7 original B minute starts,0 automatic paid
calls. Native handoff status:implemented=true/financially_authorized=true.
Gateway-only restart loaded d55045d capture/speech bounds; Brain remains2887ac9.
No firmware/phone/C changes or new provider connection. WAL-aware backup of
original/extended B, A, Live, Realtime and Owner ledgers plus configuration:
run/hardware-a/backups/20261113T151453169578Z. All financial table fingerprints
unchanged before/after. A uses its separate grant and persistent attempt batch,
not the phone or spent background expert grant. First transferred question uses
no additional STT. Actual physical B->A/CLI/TTS streaming is awaiting Owner.
Owner received one manual scenario; no paid developer trial was started.

Owner's consolidated answer explicitly permits24h, one manual start from the
existing seven B minute starts, up to2 A turns via Codex SOL_HIGH/high <=90s each,
context<=3000 estimated tokens,result<=6000chars; <=2 STT attempts x26s and
<=6000 TTS characters total, $1 API estimate, no automatic paid trials/retries.
This supersedes "pending approval" below; activation/checkpoint follows.
Gateway A sample/packet buffer is now explicitly26s even when base mode is B;
batch voice requests permit3000chars/turn, retaining1600 for existing non-batch A.
24 free handoff/gateway regressions passed. Firmware unchanged; no paid start.

## B -> actual A candidate (2026-11-13, source/free acceptance)

**Runtime applied:**2887ac9fb98ccee0f4bd5f36d613f1afe67043af, private HTTPS
https://plan.tailffc57c.ts.net:18786/device-next. Gateway realtime_b; original B
ledger7 starts remaining,0 active/0 pending hangups; extended spent package
disabled without refund. A handoff implemented=true, financially_authorized=false.
Prepared A grant remains disabled pending Owner's consolidated budget answer.
No provider opened during preparation/deployment. Phone/C policies/ledger and
installed firmware0.4.3 unchanged. Idle deployment backup:
run/night-train/backups/20261113T150238930850Z. Supervisor/Bridge/media services
were preserved; owned Brain/web restarted, gateway recycled for old B config.
422 targeted checks passed (391 handoff/native/modes +31 gateway/Owner/recovery),
plus5 local LiveKit/aiortc peer checks. No physical A handover/CLI/TTS PASS claimed.

For a future enabled A allowance, immediate financial rollback is to disable
run/hardware-a/policy.json (do not delete/restore its usage.sqlite), stop any
active A conversation by device hold/turn cancellation, and keep the original
B mount/config. The current A proposal is already disabled. Provider unknown
hangups remain explicit blockers; no automatic cross-engine paid fallback.

Owner explicitly resumed implementation of actual expert MODE handover. The
board B manager now uses NativeHandoff + existing ConversationModes, not a new
Brain/ExpertJobs loop. A direct "экспертный режим" or current confirmed server
mode offer cancels native speech, closes B and waits for confirmed provider
hangup. Unconfirmed hangup/503 denies A. Old physical playback must drain before
A output. Gateway reuses the original question with existing /chat/voice/stream,
without second STT or another question/tap. A streams sentence/audio chunks;
the first audio was asserted BEFORE final text in a free mock-stream test.
Short permitted B history goes to existing guest RAM flow, never private archive.
Question snapshot, fixed operation ID, identity ownership and first-question
checks prevent task replacement/duplicate mode creation; Stop targets actual A
turn ID. End/idle clears the transferred RAM seed. Phone/C defaults preserved.

**Not yet a fully accepted physical conversation.** Source is prepared; current
predeployment runtime was270f8f7. Installed firmware0.4.3 unchanged. The
first transferred question is automatic; further A questions retain existing
device touch/capture behavior. Continuous automatic A followups without a new
touch are NOT implemented/claimed. No false promise that Sol guarantees low TTFA.
gpt-live-transcribe does not support server_vad: official transcription docs were
checked; no unsupported parameters added to simulate automatic phrase endings.

Separate hardware A admission uses existing ExpertBudget/ExpertPolicy, disabled
proposal in run/hardware-a/policy.json:2 A attempts,SOL_HIGH,90s CLI each,
context<=3000 estimated tokens,result<=6000 characters,TTS<=3000 chars/turn.
Gateway finite batch counts failed speech attempts too across dates/restarts;
historical daily/CLI/B/C ledgers never reset. This proposed grant is NOT approved
or enabled. Previous one Sol task is spent; phone identity/grant is not borrowed.
No automatic paid provider test, TTS synthesis or CLI task was run.

Free acceptance:391 targeted tests passed;5 real loopback LiveKit/aiortc peer
scenarios passed separately (including mode handoff, Stop/network/drain failures).
Actual household acoustic/CLI/TTS acceptance awaits an explicit remaining A grant.

## Owner correction: expert MODE A is not background ExpertJobs

Owner's latest manual board B trial actually reached Codex CLI SOL_HIGH
(gpt-6.1-sol/high), completed in about43.74s, recorded CLI usage8442 tokens.
It was NOT an A mode handover. ExpertJobs buffered the entire result; a subsequent
short acknowledgment changed the turn revision, making voice_deferred=true.
The session then closed by followup_timeout. This confirms CLI execution, but
FAILS spoken-result delivery and FAILS the intended expert-mode acceptance.
The expert had no web/source tool and returned an honest source abstention;
fresh-news verification is NOT confirmed. Household text/result/IDs stay private.

Owner clarified the desired route is actual transition into existing mode A:
close B safely -> retain allowed question/context -> existing streaming CLI /
SpeechFormatter / sentence-TTS -> subsequent conversation in A. This supersedes
treating the background ExpertJobs scenario as the requested mode switch.
Existing ConversationModes/live coordinator and legacy voice stream must be
reused. Hardware B->A transition is NOT implemented/accepted yet. Do not label
queued ExpertJobs as "expert mode enabled" or guarantee lower latency from model
choice. Ordinary task delegation remains a separate operation.

The separate180s B start and one Sol task are consumed, not renewed/refunded.
Reported B response estimate$0.04088608 excludes transcription and is not the
$1 reservation or a final invoice. No active B session/pending B hangup remains.
Original seven minute B starts and C accounting remain untouched. No new paid
trial, firmware change, runtime deployment or implicit A STT/TTS allowance here.

## 2026-11-13: separate long B trial / one-phrase wake preparation

**Applied checkpoint:** Brain runtime270f8f782db9b988b9cabead816bc4e0524e5baf,
gateway remains realtime_b, extended manual grant enabled,1 start remaining,
0 starts/0 reserved estimate/0 pending hangups at activation. Separate Sol High
grant1 remaining; offline CLI isolation verified (mock HTTP1,real requests0).
Original B7 remaining. C/phone policies and all historical ledgers unchanged.
No firmware flash. Owner was invited to manually test; real CLI result NOT_RUN.
Free final checks:349 passed,4 optional peers skipped in regression run;
the4 loopback LiveKit/aiortc peer tests subsequently passed with actual local
test configuration. Earlier invocation with an invalid config path failed before
media setup; it did not call OpenAI. Portable C++ buffer test also passed.

Diagnostic firmware0.4.4-dev-one-phrase-local BUILT in pinned IDF image, NOT
INSTALLED; app2711984 bytes,34% free, SHA256
87967cd0230511419cc228d4e270d73a483b8093c57abe176a6cd19b163cbf0e.
Build retains the original diagnostic model1f3b425b...3010 and wake_route=0.
New variant pilot dd93bc89...bedfd (29736 bytes) was trained once locally,
but FAILED validation (11/15 hits,11 false events); held-out test15/15 hits,
17 false events/198 negatives over617.61 synthetic seconds. Human trials0.
No claim of reliable household/stress coverage; ambient qualification was not
run after first gate failure. Model not installed or routed to paid services.
[Pilot evidence](../firmware/spotpear/microwake/variant-pilot-report.json).
Positive PCM uniqueness also limits accent claims:15/15 distinct clips for each
Piper voice,9/15 eSpeak and8/15 each RHVoice voice. Some written stress forms
synthesize identically; five spellings are not five verified acoustic variants.
Runtime PSRAM/performance of the new buffer remains untested on hardware.

Deployment backup:run/night-train/backups/20261113T132534808523Z. Trial rollback:
idle `scripts/board_b_trial.py rollback`, then guarded idle Brain restart to load
the restored original B mount. Never restore usage databases. Rollback refuses
unconfirmed trial provider closes; resolve those through existing admin recovery.
The original firmware0.4.3 and touch remain available throughout.

Owner explicitly approved ONE manual board B session <=180s, <=12 responses,
<=2048 output tokens/response, $1 estimated API allowance (not guaranteed invoice
cap), plus ONE confirmed public-data Sol 6.1 High task: gpt-6.1-sol/high,
<=90s, context<=3000 estimated tokens, result<=6000 characters. No automatic
paid tests/retries, no C/Luna/Image allowance expansion. The original B ledger
and its seven remaining minute starts are preserved. New source uses a separate
voice-ab-b-extended ledger and separate experts ledger, expiry24h, exact enrolled
board, guest/RAM scope. Expense consent does not grant personal memory/adult
identity. Unknown provider hangups cannot be bypassed by rollback to old B.

Source: board_trial.py, scripts/board_b_trial.py; stage/idle deployment/activate
are distinct operations. A source-required question can offer Sol analysis after
a real server source abstention; it cannot start until actual task confirmation.
A stronger CLI with web tools disabled is NOT independent verification of recent
news: the offer explicitly preserves this limitation. Expert state uses existing
device scene protocol. This is mock-tested, not a completed real CLI trial.

Owner confirmed the second topic in the recent device B conversation was intended;
the journal's topic change is not evidence of an ASR error. Measured B response
estimate $0.02332976 excludes separate gpt-transcribe; equivalent60s Live voice
at the verified $0.05/min is $0.05 plus backend. Rough sample comparison is about
2x cheaper for B, not a universal price/quality claim or final invoice.

Wake: the installed detector is diagnostic, not wake-to-Brain. Existing corpus
already had both Russian stress variants; adding strings does not qualify KWS.
New isolated six-voice offline corpus adds five pronunciation forms. One bounded
CPU training run is in progress; no paid training/model calls. New one-phrase
buffer keeps1s local prefix + bounded12s total in PSRAM during connection setup,
then drains once to the existing audio engine. Overflow fails closed; no silent
truncation, idle uplink, recordings or second STT. Portable C++ prefix/order/
overflow/zeroization checks passed on build host. A diagnostic0.4.4 candidate is
being built from a COPY of installed0.4.3; it does not enable cloud wake or flash.
Acoustic recognition/false wakes/same-utterance delivery remain unconfirmed.

Validation checkpoint:348 passed,4 skipped across board/native/expert/quality/
half-duplex suites before the final scene helper; remaining local-peer and final
checks follow. Runtime at this checkpoint remains9819af6; installed firmware
remains0.4.3-dev-media-ready. No paid developer call was made.

## First manual hardware B conversation: partial acceptance, limits/source gap

Owner провёл один настоящий разговор на колонке и подтвердил слышимые ответы.
Encrypted diagnostic journal содержит ready: gpt-realtime-2.1-mini/marin, два
input transcripts, один gobot_tool request/result, три provider response attempts.
Live не использовался. Backend отказал в ответе на актуальный факт: проверенный
источник для такого запроса не подключён в этом аппаратном пакете. CLI/Luna/Image
этому пакету не разрешены; попытки эксперта не было. Это не «вообще нет интернета».

Две provider responses завершились incomplete/max_output_tokens (cap512), затем
session_time_limit (60s). Один turn имеет client_playback_reported/truncated,
второй playback unconfirmed_or_interrupted/truncated. Это не полный диалоговый/
акустический PASS. Вопрос о возможной ошибке распознавания второго запроса
Owner подтвердил как намеренный: отдельный transcript сам по себе не доказывает речь.
Исходное аудио не сохранялось. Тексты домашних вопросов/ответов не публикуются.

B:7 sessions remaining,1 reserved estimate$0.125; reported response estimate
$0.02332976 excluding separate transcription (не invoice/final total). Pending
B hangups=0, active=0; quota/ledger не сбрасывались, developer paid calls=0.
Лимиты512/60s/8 sessions не повышались. Следующий шаг — развести source readiness,
ASR и test truncation; не выдавать transport/несколько слышимых реплик за готовность
полного домашнего помощника. C quarantine/unknown usage по-прежнему сохранены.

## Owner confirmed web B; column switched to manual hardware B acceptance

Owner подтвердил работу B в вебе и попросил проверить его на колонке. Изолированный
BoardRealtime адаптер подключён явным host mount flag, gateway переключён с live_c
на realtime_b. Runtime **9819af68a04a191b6a51c4f9f1beb681fd427d64**. На устройстве
осталась **0.4.3-dev-media-ready**, без flash/OTA/NVS/wake_to_brain изменений.

Точный model gpt-realtime-2.1-mini, marin. Прежний отдельный аппаратный пакет:
8 ручных запусков по60s, максимум8 ответов×512 output tokens/сессию,
gpt-transcribe, $1 estimate, no CLI/Luna/Image/retries. Authorization/caps не
менялись, включён только enabled. На момент активации:8 remaining,0 reserved,
0 provider sessions,0 pending B hangups. Phone grant не используется.
C ledger/orphan final=false/reserve60s сохранены, C quarantine не отключён.

Listening→Thinking→Speaking→Listening: streaming Opus/WSS→existing local LiveKit/
WebRTC, микрофон закрыт во время ответа; новый вопрос после generation+provider
drain+physical playback activity ACK+queue drain+echo guard. Отсутствующий playback
ACK закрывает путь, не выдаётся за успех. Первый вопрос/конец фразы через VAD,
без второго касания; silence10s/utterance30s/session60s bounds. Отдельный Stop.
Прогноз погоды разрешён как read-only инструмент, настройка устройства по-прежнему
запрещена этому гостевому пакету; regression это проверяет.

Free evidence:22 tests PASS с двумя настоящими local aiortc peers/loopback LiveKit
(conversation,Stop,network loss,missing playback ACK), без OpenAI; затем96 targeted
regressions PASS. Board home profile/weather configured проверены без координат.
Готовность API enabled=true,8 remaining, active=0; WSS gateway ready realtime_b.
Физический разговор B/акустика **ещё не подтверждены**; Owner приглашён к двум
коротким вопросам с одним касанием. Автоматические платные пробы не выполнялись.

Config/financial WAL backups: `run/voice-ab-b/backups/20261113T120756639119Z`;
Brain/web source backup: `run/night-train/backups/20261113T120757795059Z`.
Откат только после idle: `.venv/Scripts/python.exe scripts/board_b_enable.py rollback`.
Это возвращает прежнюю C gateway config/выключает B, **не восстанавливает ledger**
и не объявляет C quarantine resolved. Прежний C может оставаться недоступным из-за
неподтверждённого расхода. Веб B/A/C сохранены. Master unchanged, PR draft.

## Owner: B требовал повторных касаний — исправление автоматического диалога

Причина найдена в /device-next: NativeVoice.followup был подменён текстом
«Нажмите Говорить», а первый вопрос запускался pttStart и ждал ручного pttEnd.
Подмена удалена; новый web B вызывает server-acknowledged listen/server_vad уже
для первого вопроса. Кнопка включает разговор один раз, окончание фразы делает
VAD, Brain создаёт ответ. После server+client playback drain ACK и echo guard
микрофон включается автоматически, в той же сессии. Нет второй STT, ручного commit
или новой provider session между репликами. Native legacy PTT API/defaults сохранены.

Проверены бесплатно: первый вопрос +2 продолжения; no response.create до речи;
повторный пакет не создаёт ответ; generation.done не включает микрофон до drain;
случайное касание не обрывает ответ; double tap не очищает первые слова; Stop
во время listen ACK не возвращает микрофон; старый turn_complete игнорируется.
10 секунд ожидания без речи → нормальное закрытие, не ошибка. Непрерывный шум/
незаконченная реплика ограничены30 сек без отправки обрезанной команды.
96 targeted tests PASS, production JS Node fixture3 ответа/1session/0provider calls;
Chromium390×844 regression PASS. Это не физическая Safari/acoustic приёмка.
Платные B/C/STT/TTS пробы не запускались, quotas/ledger/firmware не менялись.
Установлено в runtime **3de2eaa53873437203339242c5f66fdecdf4944c**, preview assets
cache version b-dialogue-1. WAL/config/source backup20261113T094229295444Z.
Фактический HTTPS /api/realtime/status сообщил automatic_dialogue_version=1;
новая страница/JS проверены, private Chromium smoke без TLS bypass PASS.
Financial tables/policies совпали с backup; B/C active=0. Платная phone voice
приёмка ожидает Owner, автоматический provider test не запускался.


## Owner-reported manual speech failure — hotfix

После публикации Owner сообщил «не работает». Runtime logs подтвердили отказ
в `/api/v1/next/transcribe`: `web_stt` ошибочно считался developer origin, затем
web gateway пытался декодировать non-JSON500 и скрывал причину. Это происходило
до обращения к STT API. Аналогичная ошибка была в origin `web_tts`.
Исправлены строго эти Owner manual origins для kind=realtime с прежними binding,
quota/spend checks; никакие grants/caps не повышены. Отказы теперь JSON403/502.
Добавлены HTTP tests с fake provider и настоящим budget ledger (success + отказ
по лимиту);46 targeted checks passed, включая безопасное принятие существующих workers
прежним process manager без их перезапуска.
Голосовой provider/human acceptance по-прежнему не заявлены. Готовность прежнего
отчёта относится к text/fixture/browser paths, не к проверенному платному голосу.
Hotfix установлен: **be5474fcc33c4b171a5459984a555916fc1a225d**.
WAL backup `run/night-train/backups/20261113T071057720168Z`; source rollback
предыдущего runtime4beb530 сохранён. Прежний process manager получил explicit
adoption существующих проверенных workers: manager process перезапущен без
остановки workers, затем только Brain/web обновлены. Bridge/Voice/Images/LiveKit/
board gateway сохранены. HTTPS/clock/real weather smoke PASS, financial rows и
policies неизменны. Новая реальная speech/API trial не выполнялась.

## Night Train v1 — действующий web preview

**[Открыть /device-next](https://plan.tailffc57c.ts.net:18786/device-next)** ·
[Утренний отчёт, evidence и откат](night-train-v1/MORNING_REPORT_TEMPLATE.md).
Branch `codex/hybrid-web-vnext` поверх71dcb18; recovery032e4ea/B сохранены.
Первый Night Train runtime4beb530; актуальный runtime hotfix **be5474f**, web source **168faae**.
W0–W8 доведены до integrated web candidate: contracts/реестр поверх Quick Intents,
deterministic preflight/operation IDs, scoped context, SQLite timers, Open-Meteo,
voice library100/100 и RAM narrator/Web Audio. Owner-only flag не даёт новых quotas.
Платные STT/TTS/B только вручную с прежним admission, checkbox OFF.

**Финальный полный pytest:2379 passed/18 skipped/1 xfailed/118 subtests,260.48s.**
Предшествующие73 и559 targeted PASS.150 authored semantic cases,34 API/security/media regressions;
независимый Gemini/holdout NOT_RUN. Chromium390×844 S3 fixture + production HTTPS,
без TLS bypass/overflow/JS errors; paid boundary calls=[]. Private smoke: clock,
реальный прогноз завтра→суббота PASS, old/new pages200, Host/authority attacks denied.
Null в16-м дне Open-Meteo больше не ломает полный прогноз ближайшего дня.

WAL/config/source/web backups; два guarded idle-only Brain+web restart (deployment
и real-source fix); остальные services/LiveKit/плата не перезапускались. Financial
rows/policies совпали с backup. Flag rollback проверен: preview403, old device200.
C:221 confirmed seconds/$0.1841667 estimate; orphan final=false/reserve60s/$0.05
сохранён, это не предел неизвестного счёта. Recovery использован, не продлён.
Hardware B отдельный8×60s/$1 пакет OFF, не deployed. Master неизменён, PR draft.

Candidate0.4.4-night-contract собран отдельно:2711488bytes,34% partition free,
SHA fe624dc9f020c4be738d05bb458cf800dcc16990a3ee4d1e8a5a2c3282b0d141.
[Hardware contract](../firmware/spotpear/vnext/CONTRACT.md), НЕ установлен.
Installed0.4.3/NVS/KWS/audio сохранены. C text handover BLOCKED; manual paid voice,
iPhone/Spotpear acoustic acceptance NOT_RUN. WEB_READY не означает PASS всех модулей.
Быстрый откат: `.venv/Scripts/python.exe scripts/night_preview.py disable`.
Ниже исторические этапы; текущий раздел и утренний отчёт приоритетны.

Обновлён 13 ноября 2026 года (UTC; 12 ноября на PLAN). Аппаратная ветка PLAN — `codex/spotpear-bringup-plan` от `bffaa24`.
Этот файл описывает **реализованный код, проверки и ограничения**. Требования
остаются в [единой целевой спецификации](GOBOT_HOME_TARGET_SYSTEM.md).
Описание задуманной функции не означает её готовности.

## Актуальный обзор на момент остановки разработки

### Последующее ограниченное поручение: Controlled Voice A/B

#### Применение C recovery и один ручной тест Owner

Актуальное состояние заменяет подготовительный статус ниже. В runtime Brain
развёрнут **`e623dde0821af18dac1067782470efd5d01bdbde`**: восстановление из
`032e4ea` и исправление отображения неизвестного резерва после UTC rollover.
Сравнение с прежним runtime `59e1280` подтвердило изоляцию изменений в
`live.py`, `live_api.py`, `live_budget.py` и новом `live_recovery.py`.
Модель GPT-Live 1, marin, media path и firmware **0.4.3** сохранены.

Перед применением подтверждены idle Brain/B/C/gateway. Остановлен только
аппаратный gateway; loopback-проверки подтвердили отсутствие старой LiveKit
комнаты и активной Brain-сессии. WAL-aware backups Live/Owner SQLite сохранены;
затем записаны `orphaned_unconfirmed` и Owner approval на **один** ручной запуск,
до **60 секунд**, окно **45 минут** (до 02:20:32 UTC / 23:20:32 São Paulo).
Перезапущен Brain worker под существующим supervisor и тот же аппаратный gateway.
Phone gateway, Bridge, Voice, Images и LiveKit не перезапускались.

Бесплатная проверка readiness после применения: C enabled, blocking_previous=0,
approval uses=0, старые calls/Owner attempts полностью совпадают с backup.
Новых provider calls от разработчика не было.

**Затем Owner выполнил разрешённую ручную пробу.** По его сообщению, прозвучали
погода на сегодня и завтра, удержание завершило разговор. Ledger подтверждает
ровно одну новую сессию и terminal usage **51 секунда**, **$0.0425** по действующему
оценочному тарифу. В серверном отчёте две реплики, final_usage_confirmed=true,
причина закрытия `session_time_limit`; отдельное срабатывание hold Stop этим
отчётом не доказано. Перебивание также не принято: Owner не смог отличить его от
последовательного вопроса. Индикация готовности к следующей реплике недостаточно
понятна; фиксируем дефект, без изменения прошивки/голосового тракта в этой итерации.

Все исходные записи четырёх предыдущих calls и Owner attempts полностью сохранены
по значениям строк. Теперь подтверждены **221 секунда / $0.184167**, отдельно
остались **15 observed seconds, final=false, резерв 60 секунд / $0.05** старой
сессии. Резерв не является верхней границей неизвестного провайдерского счёта.
Пакет 50 содержит 5 попыток, но recovery allowance **1/1 использован**: новых C
запусков сейчас нет, enabled=false ожидаем. Оставшиеся 45 попыток общего пакета
не являются автоматическим расширением согласованного допуска восстановления.

Приватные backup/rollback и до/после evidence:
`data/hardware/gobot-v1/recovery/deployment-20261113T013529Z/`, плюс WAL backups
в соседнем каталоге команды recovery. Возврат: в idle остановить gateway,
восстановить три исходных Live-модуля из deployment backup (`59e1280`),
перезапустить только Brain и gateway. **SQLite/Owner policy не откатывать**:
append-only recovery и новая подтверждённая трата должны остаться. Старый код
снова блокирует неподтверждённую сессию; это безопасный, но ограниченный rollback.

#### Независимая бесплатная подготовка аппаратного B

В исходниках подготовлены `board_realtime.py`, `board_realtime_api.py`,
`spotpear_realtime.py`, `spotpear_half_duplex.py` и опциональная ветка
`realtime_b` существующего gateway. Используются прежние NativeSession/Brain,
identity, инструменты, visuals и общий journal. Второго Brain/Family DB нет.
Конструктор NativeSession manager допускает общий journal без второго writer;
voice lease запрещает одновременные B/C одной колонки. Неподтверждённые расходы
C не участвуют в admission B; собственные B hangups при этом блокируют B.

B фиксирован: **gpt-realtime-2.1-mini / marin**, отдельный ledger и binding платы,
**8×60 с, максимум 8×512 output tokens/сессию**, gpt-transcribe, общий оценочный
допуск $1. Нет CLI/Luna/ImageGen, заимствования phone binding, смены модели или
автоматических платных retries. Резерв оценки выводится из persistent попыток;
transcription оплачивается отдельно и не объявляется включённой в подтверждённую
response cost. Абсолютный предел invoice не гарантируется.

Полудуплекс: Listening → Thinking → Speaking → Listening. Микрофон в Thinking/
Speaking потребляется, но в модель идёт тишина; накопленное эхо не проигрывается
следующему вопросу. Возврат к Listening требует generation end, provider output
drain, пустых relay-очередей, свежего device playback ACK после последнего пакета
и echo guard. Затем подтверждается effective VAD config (create_response=false,
interrupt_response=false). Codec flush не закрывает encoder между ответами.
Stop использует **существующее удержание** на 0.4.3; короткий случайный tap во
время ответа по-прежнему защищён. Новый жест без прошивки не обещается.

Бесплатные проверки: 25 passed с опциональным loopback LiveKit, включая четыре
прогона двух реальных **локальных** aiortc peers: диалог, отмена, потеря control,
нет device ACK. Это синтетический звук/эмуляция ACK, не физическая приёмка B.
Исправлена обнаруженная в таком прогоне ошибка: повторяющиеся idle heartbeats
бесконечно продлевали echo guard. Проверены также binding/guest ACL, budget,
дедупликация, запрет раннего followup и отсутствие второго journal writer.
Общая регрессия после этих изменений: **2154 passed, 18 skipped, 1 xfailed,
118 subtests passed** (208.42 секунды). Опциональные local LiveKit проверки выше
выполнены отдельно; skip не выдан за аппаратный успех.

**B не развёрнут и не подключён к production FastAPI** (его status route — 404).
Нужны отдельная приёмка source diff, opt-in подключение router к текущему Brain,
контролируемое включение board-only policy и ручное переключение idle gateway.
Полная реальная B-сессия и физический playback ACK ещё не проверены. B allowance
в рабочей среде не расходован; платные автоматические проверки не запускались.

#### Подготовительный checkpoint 032e4ea: административное восстановление C

Ниже сохранено состояние подготовки, **до применения**, описанного выше.
Это уточнение заменяет требование бессрочно ждать provider ACK из исторической
контрольной точки ниже. Отсутствие `session.closed` остаётся финансовой
неопределённостью, но может быть отдельно согласовано владельцем.

В исходниках подготовлены `live_recovery.py` и локальная команда
`scripts/voice_ab_recovery.py`: append-only события `orphaned_unconfirmed`,
отдельный Owner risk ACK, ограниченное число новых запусков, срок до 24 часов.
Новые таблицы находятся в существующем Live usage SQLite; исходные calls,
`final=false`, observed usage и Owner reservations не переписываются.
Допуск расходуется атомарно вместе с новой Live reservation, действует только
для прежнего device/client/profile epoch и не расширяет исходный бюджет.
Смена привязки Owner делает согласование недействительным.

Операторская процедура (подготовлена, **не выполнена на рабочем C**):

1. В согласованное окно остановить аппаратный gateway. Скрипт сам не останавливает
   сервисы; при доступном listener отказывается продолжать. Убедиться, что разговор
   не активен: два authenticated loopback Brain status checks.
2. Проверить отсутствие только старой комнаты `gobot-<application session ID>`
   через loopback LiveKit RoomService. По умолчанию команда только проверяет.
   `--apply` может удалить именно эту старую комнату и повторно проверить отсутствие;
   никакого OpenAI attach/retry/new session при этом нет.
3. Перед изменением SQLite сохранить WAL-aware backups Live и Owner usage.
   Записать `orphaned_unconfirmed`, не называя это provider-confirmed close.
4. Только после явного согласия Owner на неизвестный прежний расход применить
   `--accept-unknown-provider-cost --max-new-sessions 1 --hours 24` вместе с
   `--apply --session <приватный application ID>`. Без этого ключа новых запусков
   не разрешается. Команда предназначена локальному администратору, не голосу/LLM.
5. После отдельной приёмки развернуть проверенный код, восстановить gateway и
   начинать новую беседу только вручную. Создаются новые application/provider
   session и conversation scope; старые provider history/actions не переносятся.
   Подтверждённое впоследствии terminal usage может штатно закрыть старую запись,
   не удаляя историю административных решений.

Остаточный финансовый риск: окончательная длительность старой provider session
неизвестна; резерв 60 секунд и последнее observation 15 секунд не ограничивают
провайдерский счёт. Локальное освобождение ресурсов прекращает наш медиатракт,
но не доказывает прекращение тарификации у OpenAI. Новый ограниченный допуск
не погашает эту неопределённость. Owner risk ACK ещё **не применён**.

Приватный offline support packet сохранён в
`data/hardware/gobot-v1/support/20261113T011308575725Z/`; исходные ID, UTC journal
bounds, usage и manifest находятся только на PLAN. Project ID, request ID и
точное время прежней 503-попытки не были сохранены и отмечены отсутствующими;
новых запросов ради их восстановления нет. Обращение не отправлено.

Новая реализация проверена: **53 passed** (`test_live_recovery`,
`test_voice_ab_recovery`, `test_live`, `test_live_native_tools`,
`test_live_control_diagnostics`), только mocks/локальные временные SQLite,
включая 503, отсутствие ACK, scope/expiry/Owner checks, конкурентный admission,
WAL backup, exact-room cleanup и новый разговор без старых operations.
`git diff --check` пройден, help административной команды проверен. **Не развёрнуто**:
эталонный C и установленная 0.4.3 не изменены, B hardware adapter ещё не готов,
платных бесед и пятиминутных разрешений в этом проходе нет.

#### Контрольная точка C: неподтверждённое закрытие

Owner уточнил строгий порядок: восстановление управления C, затем аппаратный B,
бесплатная приёмка, ручное переключение. Одна ограниченная административная попытка
attach/close **существующего** provider ID получила HTTP 503 (InvalidStatus).
Она не создаёт новую voice session; новых paid conversations/повторов не было.
Ledger и cleanup_attempted не сброшены, final ACK не подделан.

В текущем C-пакете использовано 4 из 50, осталось **46**. Три закрытия подтверждены:
57+57+56 = **170 секунд**, оценка $0.141667 по действующему учёту. Четвёртая сессия:
последнее cumulative observation **15 секунд**, final=false, reserve 60 секунд.
Это не окончательная длительность и не доказанный денежный потолок. Дополнительный
B-пакет 8×60 с отдельно согласован, но не применён к аппаратному маршруту.

Историческая причина предупреждения известна только как sideband_disconnected:
предыдущий catch не сохранял класс ошибки/close code, поэтому утверждать, что это
точно сетевой разрыв или конкретный parser defect, нельзя. Локально добавлены
безопасные kind/числовые close/status diagnostics без raw exception text. Status
теперь умеет показывать live_previous_finalization_unconfirmed вместо ложного ready.
Проверено 27 существующих Live/native-tool fixtures + 1 redaction test, все без API.
Изменения **ещё не развёрнуты**, firmware 0.4.3 и эталонный runtime C сохранены.

**Процедура административного согласования Owner (не автоматический обход):**

1. Не открывать новые C-сессии, не переносить расход в B и не удалять pending row.
2. В том же API-проекте проверить доступные session/usage записи. Если кабинет не
   показывает individual session, получить подтверждение провайдера/support по
   сохранённому provider ID. Идентификаторы и временные метки — приватно в PLAN,
   не в публичном issue; агрегат суточного расхода не равен final usage этой сессии.
3. Нужны подтверждение закрытого состояния и окончательные usage seconds либо
   формальное объяснение невозможности получить их. HTTP 503/404, истечение
   местного таймера или отсутствие звука таким доказательством не являются.
4. Сохранить исходное подтверждение, время и provenance; WAL-aware backup ledger.
   Если затем получен настоящий session.closed — применить штатное observe(final).
   Внешнее административное подтверждение должно иметь отдельную запись provenance,
   оно не называется полученным WebSocket ACK. Пока такого пути согласования нет,
   исходный final=false сохраняется и C остаётся заблокированным.
5. После разрешения инцидента допускается одна явная operator cleanup-проверка того
   же ID; не цикл reconnect и не автоматический reset cleanup_attempted. Только
   затем проверить C readiness без новой платной беседы и переходить к сравнению.

Общая готовность к ручному A/B сейчас **BLOCKED**, B hardware adapter не установлен,
пятиминутные разговоры не разрешены текущими минутными grants. Успешный voice A/B
и вывод об экономии моделей не заявляются.

Владелец разрешил только подготовку и ручное сравнение C/B, не общее возобновление
разработки. Сообщил положительную субъективную оценку установленной 0.4.3 Live:
быстро, естественно, хорошее распознавание; объективная слышимая задержка/стоимость
сравнения ещё не измерены. Прошивка и C сохраняются как эталон.

Аудит: существующий B — `realtime.py`, `realtime_api.py`, `realtime_contract.py`,
`realtime_budget.py`; marin, общий Brain/Tools/Visual/Memory policy. Есть server VAD
с interrupt_response=false и команды PTT/followup/playback/close. Аппаратный
`gobot_device_gateway.py` пока не имеет B-маршрута; `spotpear_live.py` специфичен
для Live и не переименовывается под Realtime. Новый firmware не требуется по
проверенному media-ready/continuous WSS протоколу, но его применение к B должно
пройти бесплатный transport acceptance.

Минимальные изменения: отдельный B media adapter с тем же Opus/LiveKit/WebRTC;
Listening/Thinking/Speaking и микрофонный gate, drain ACK и измеренный echo guard;
изолированный серверный переключатель и отдельный board budget, без изменения C.
Проверить replay/Stop/Close/ACL/usage на mocks и локальных peers до ручного запуска.

Owner явно разрешил новый B-пакет: **8 ручных сессий по 60 секунд**, до 8 ответов
по 512 output tokens, gpt-realtime-2.1-mini + существующая gpt-transcribe input
transcription, оценочный серверный предел $1, без CLI/Luna/Image/авторетрая.
Это согласие пока не объявлено работающим аппаратным B: адаптер и admission ещё
не внедрены. Эталонные policy/config/release сохранены приватно, текущие лимиты C
не сброшены и не перенесены на B. Пятиминутный lifetime не разрешён этим пакетом.

Отдельный блокер C: после sideband disconnect остался provider session с
final_usage=false/cleanup_attempted=true; последующие create отклоняются до
подтверждённого завершения. Подделка final usage/очистка ledger не выполнялись.
Оценка моделей и таблица результатов пока **NOT_RUN**; восемь вопросов из Owner
ТЗ распределяются по минутным сессиям: приветствие/небо+закат; таймер/погода;
объяснение ребёнку/нет интернета/контекст; тихая речь/числа/TV/Stop — отдельные пробы.
Для каждой пары сохраняются exact model/voice, tool outcomes, provider usage и
клиентские playback ACK; слышимую задержку оценивает владелец отдельно, без подмены
server TTFA и без p95 на малой выборке. После сравнения — C default, draft PR, no merge.

**12 ноября 2026, America/Sao_Paulo. Разработка приостановлена по прямому указанию владельца.**
В этом checkpoint обновлена документация; новый код, прошивки и платные пробы не запускались.
Работающие сервисы и разрешения не отключались. Следующие этапы ниже — зафиксированные
незавершённые работы, а не разрешение продолжать их автоматически.

### Что есть сейчас

GoBot — один существующий Brain на PLAN, браузерный интерфейс и физическая круглая
колонка Spotpear. **Прототип работает частично, полная продуктовая приёмка не завершена.**
На колонке установлен **0.4.3-dev-media-ready**, подключение к Brain разрешено, gateway
работает в `live_c`. Рабочий запуск — касание. Русское локальное «ГоБот» установлено
как диагностический детектор, но **wake_to_brain=false**: разговор по слову ещё не принят.

| Компонент | Фактическая версия / состояние |
|---|---|
| Устройство | Spotpear EN-V5 With-B-1, ESP32-S3 rev 0.2, flash 16 МиБ, PSRAM 8 МиБ, круглый LCD 240×240, ES8311 |
| Установленный app | 0.4.3-dev-media-ready, 2 711 328 байт; flash verify, USB boot, Wi-Fi и enrollment подтверждены |
| SHA-256 app | `81eb1ed149b79d943057d17a9569f630f64b735409dd2fbdeb0a9186fc145386` |
| Brain runtime | `59e1280139b25582053478000f1a62b41b20ec2a`, подтверждён authenticated status; последующие commits документации runtime не меняют |
| PLAN | `codex/spotpear-bringup-plan`; code checkpoint 59e1280, документация до остановки cefeaf4; dirty tree перед обзором отсутствовал |
| GitHub | `codex/spotpear-hardware-bringup`, code equivalent 3d5eae4; [PR #1](https://github.com/anpavel84-afk/gobot-home/pull/1) открыт как draft, **не merged в master** |
| Целевое ТЗ | [Единая спецификация](GOBOT_HOME_TARGET_SYSTEM.md), [Owner issue #2](https://github.com/anpavel84-afk/gobot-home/issues/2) |

### Текущий стек и маршрут

```mermaid
flowchart LR
    ESP[Spotpear: touch / ES8311 / AEC / Opus] <-->|WSS TLS| GW[PLAN: аппаратный gateway]
    GW <--> LK[Локальный LiveKit media relay]
    LK <-->|aiortc / WebRTC audio| LIVE[OpenAI gpt-live-1]
    GW <-->|HTTP / SSE| BRAIN[Единый GoBot Brain]
    LIVE <-->|Live sideband / client delegation| BRAIN
    BRAIN --> TOOLS[Погода / часы / таймеры / настройки]
    BRAIN --> DATA[SQLite / Family / ACL / Context]
    BRAIN --> VIS[Общий Visual Pipeline]
    BRAIN --> EXP[ExpertJobs / CLI Bridge: отдельный допуск]
```

| Слой | Стек |
|---|---|
| PLAN backend | Python 3.14.4 в текущем venv, FastAPI 0.136.3, Uvicorn 0.49.0, Pydantic 2.13.4, asyncio, SQLite |
| HTTP / WebSocket | httpx 0.28.1, websockets 16.0; локальные сервисы, приватный Tailscale HTTPS для браузера |
| Host media | aiortc 1.16.0, PyAV 19.0.2, LiveKit Python 1.2.1, PyJWT 2.10.1; LiveKit Server 1.13.11 на loopback |
| Firmware / build | Существующая XiaoZhi/ESP-IDF 6.0.1, ESP-SR 2.4.7, LVGL, ES8311, Opus; закреплённый Docker image, Linux build host vmi3510488 |
| Аудиофронтенд | I2S 24 кГц, MIC + цифровой DAC reference; ресемплер 16 кГц, FD AFE MR/AEC; mono speaker дублируется в TX slots |
| Local wake | microWakeWord / MixedNet / TensorFlow Lite Micro, локальная обработка 16 кГц; диагностический режим |
| UI | Существующий браузерный HTML/CSS/JS, общий scene contract, физический touch UI; исходники visual language и SVG сохранены |
| Данные | Прежние SQLite Family/Memory/Context; opt-in Speaker ECAPA/SpeechBrain локально; Windows DPAPI для биометрии и debug-журнала |

Выбран **путь 2B**: LiveKit находится на PLAN, **не внутри ESP32**. Нативный LiveKit
ESP32 SDK 0.3.12 конфликтовал с закреплёнными ESP-SR/codec/audio/video components.
Глобального понижения ESP-SR не было. Второй Brain, новая семейная база,
LiveKit Cloud и прямой Gemini API не добавлялись.

### A / B / C и границы возможностей

| Режим / модуль | Реализовано | Что нельзя считать принятым |
|---|---|---|
| A — экспертный сравнительный контур | Legacy STT → CLI (существующий Antigravity Flash Low/Medium) → русский Speech Formatter → TTS; резерв сохранён | Не подменён автоматически Sol Medium; текущая физическая C↔A приёмка не выполнена |
| B — Realtime | `gpt-realtime-2.1-mini`, WebRTC + sideband, существующий Brain; сравнительный режим сохранён | Замечания владельца к распознаванию не объявлены исправленными |
| C — Live | Реальные сессии `gpt-live-1`, `delegation.type=client`, один Brain; браузерный основной C↔A | API GPT-Live 1.1 не подтверждён; Live 1 не выдаётся за 1.1 |
| Luna | Разрешённый браузерный backend `gpt-6-luna` через Responses, 2048 input /512 output, без tools/retries, один запрос одновременно; ограниченные реальные текстовые пробы были | **В текущем аппаратном допуске Luna запрещена**; наличие browser backend не означает доступ платы |
| Expert CLI | ExpertJobs/Store/Bridge и точные Argon/Astra/Sol profiles; отдельный реальный typed B → Sol High → B подтверждался | Голосовой C/колонка → CLI → голос не принят; в текущем допуске платы CLI запрещён |
| Погода / таймеры | Общие Quick Intents и Tool Executor, Open-Meteo current/forecast до 16 дней, home-location/followup, реальные серверные таймеры и сцены | Weather.com не подключён; полный LCD countdown и повторная приёмка инструментов на 0.4.3 открыты |
| Визуалы | Stage 1 по вопросу → согласованное Stage 2 по ответу; cache/Wikimedia-first/разрешённый Image API; при отсутствии фото остаётся лицо | Не все browser visuals приняты на физическом LCD; схемы/графики/фото и decode ACK на плате требуют отдельных проверок; Image API плате не разрешён |
| Семья / память | Существующие profiles, PIN, epochs, ACL, персональные настройки, локальная Speaker Identity | Биометрия не калибрована и не является авторизацией; native C/плата сейчас guest/RAM-only, `remember=false`, без личного долговременного retrieval |
| Дизайн | Пакет 192 reference screens, 72 face variants, 109 icons, 34 layouts сохранён и используется в существующих renderers | Макеты не доказывают интеграции; Figma-импорт не принят; каталог 400 сценариев не означает 400 работающих функций |

### Что менялось в аппаратной итерации

1. Сохранены factory backups, enrollment, touch UI и работающие A/B/C. На 0.2.1
   владелец услышал ответ и подтвердил постановку таймера; на 0.2.2 — домашнюю погоду
   сегодня и «А завтра?». Громкость затем доведена до 100, прирост подтверждён владельцем.
2. microWakeWord обучен и установлен; тесты выявили недостаточное качество и ложные
   события. Автоматический запуск Brain по детектору оставлен выключенным.
3. На 0.4.0 включены MIC/REF и AEC; на 0.4.1 — непрерывный C; на 0.4.2 — ACK платы
   перед созданием provider session. Старое локальное завершение каждой C-реплики
   по паузе удалено. Касание/Stop/mute и UI сохранены.
4. Исправлены переполнение startup buffer, отправка служебной тишины и скрытая
   ошибка фонового feeder в тесте. Но очередь startup оставалась и задерживала
   текущую речь: владелец подтвердил позднее перебивание, backlog достигал 3919 мс.
5. **0.4.3:** Connecting → готовность WebRTC → `gobot_media_ready` → включение capture
   и «Слушаю». Тихие слова не вырезаются; в touch-тесте нужно дождаться «Слушаю».
   Wake+question одной фразой остаётся отдельной незавершённой целью.
6. У колонки обнаружен пропущенный opt-in текстового debug-журнала. Теперь отдельная
   привязка включена; старый диалог не восстановлен. Поправлена и метка runtime:
   берётся действительный HEAD, а не неподвижный `master`.

### Проверки: доказательства разделены

| Уровень | Результат и предел |
|---|---|
| Последняя общая регрессия | **2120 passed, 3 skipped, 1 xfailed, 118 subtests passed**, 261.71 с. Без платных API; opt-in локальный LiveKit включён. Это не акустическая приёмка |
| Firmware build / install | 0.4.3 собрана, app проверен SHA-256, записан только ota_0 и прошёл verify. USB подтвердил версию, Wi-Fi, enrollment, возврат в standby |
| P0 AEC / hardware | Реальные MIC/REF и одновременный playback, нулевые read/write errors; владелец подтвердил речь поверх тестового звука. Текст/ERLE/whisper не доказаны |
| 0.4.3 free physical media | USB-активация, реальный ESP32/WSS/WebRTC/LiveKit, synthetic peer с задержкой setup 5 с: 150 uplink/142 downlink пакета, 400 mic frames во время звука, 0 ошибок, peak/current backlog **120/100 мс**, после Close upload=0 |
| Human / paid на 0.4.2 | Последняя сессия: 7 native turns, 10 local_tool_status, 6 visual_response; владелец подтвердил позднее перебивание. Это не приёмка исправления 0.4.3 |
| Закрытие последней сессии | `session_time_limit`: 60 с от старта приложения, 57 с provider usage, final usage подтверждён. Это причина окончания длинной беседы, не доказательство причины каждого короткого обрыва |
| Журнал | Real Windows DPAPI → существующий authenticated API → owner read проверены synthetic metadata; board direct read получил отказ, тестовая запись удалена. Настоящий следующий диалог после включения журнала ещё не записан/не разобран |
| Не выполнено после 0.4.3 | Human tap → погода → «Подожди, а завтра?» в той же сессии; реальный текст/смысл и акустическая задержка; визуальная приёмка новых надписей LCD |
| Ещё открыто | Тихая русская речь, многократные перебивания/эхо, шум/дальность, network drop/reconnect, последняя часть ответа, Stop/mute на конечной версии; p95 не измерен |

Программный feed, USB-команда, synthetic tone, browser playback meter и физическое
касание/услышанная речь — разные доказательства. Успешный тест/сборка не означает
человеческий PASS. [Числовая evidence](../firmware/spotpear/duplex/evidence.json),
[release manifest](../firmware/spotpear/duplex/media-ready-release.json),
[аппаратная приёмка](../firmware/spotpear/acceptance.json).

### Допуски, журнал и восстановление

На момент остановки readonly-проверка показала: gateway `live_c`, active=false,
Brain/B/C/voice streams/pending hangups/unconfirmed sessions — 0. Разрешён отдельный
пакет платы **50 ручных запусков до 60 с**: использовано 2, подтверждено 114 с,
**осталось 48**. Счётчик сохраняется между днями/рестартами; это не безлимитный
unattended stress test. Luna/CLI/Image API в этом пакете закрыты. Телефон имеет
отдельные разрешения; они не присваиваются плате. Платных автоповторов нет.
Оценка полного пакета — $2.50 по используемому учёту; абсолютный invoice cap не гарантируется.
Минутный lifetime не увеличен и автоматическая следующая платная сессия не открывается.
Настройка общего idle — 10 с; mute сам по себе provider session не закрывает.

Журнал — локальный opt-in, Windows DPAPI, retention 7 дней. Пишет нативные текстовые
гипотезы распознавания/ответа, маршруты и действия, ошибки и lifecycle; не raw audio,
embeddings, ключи, полные prompts или архив контекста. Он отделён от semantic memory,
имеет bounded queue и dropped/error counters; исчерпывающая без потерь запись не обещается.
Тексты семьи, policy, credentials, бинарники, NVS и дампы в публичный GitHub не включены.

Сохранены две проверенные factory copies, свежие полные flash snapshots и прежние
бинарники, включая 0.4.2. Guard проверяет аппаратную идентичность, protections,
хеши и разделы; `media-ready-rollback` предназначен для возврата в ACK-релиз.
**Реальная процедура rollback не упражнялась.** Не выполнять flash/restore/paid trial
лишь потому, что они перечислены в обзоре.

### Точка продолжения — только после возобновления владельцем

Следующий незавершённый шаг — человеческий тест установленной 0.4.3 и чтение именно
его нового board-journal: отделить ingress delay, модель, output queue и реальный звук.
Затем нужны оставшиеся аппаратные/инструментальные проверки, KWS-калибровка и семейная
приёмка. Разработка сейчас остановлена; новые пробы, настройка и обучение не запущены.

## История реализации и прежние отчёты

<details>
<summary>Раскрыть архив этапов. Версии, квоты, runtime и «не проверено» ниже относятся к своим датированным checkpoint, а не заменяют обзор выше.</summary>

## Дуплекс Spotpear и LiveKit, 12 ноября 2026

**Текущая диагностика задержанного перебивания.** Последняя ручная сессия на 0.4.2 содержала 7 native turns, 10 local_tool_status и 6 visual_response. Закрытие — session_time_limit (60 секунд от старта приложения, 57 секунд provider usage). Пакет: 48 запусков осталось. Ошибок шлюза 0, но текущий/peak PCM backlog — 3879/3919 мс: стартовая очередь сохраняла постоянное отставание. Текстовый журнал для платы не был включён: он был ограничен binding телефона, board scope пуст. Прошлые слова не восстановлены и не угадываются.

Исправление touch-media-ready **установлено**: firmware 0.4.3-dev-media-ready (2711328 байт, SHA 81eb1ed149b79d943057d17a9569f630f64b735409dd2fbdeb0a9186fc145386), guarded USB flash/verify и boot подтверждены. До записи сохранён свежий полный 16-МиБ snapshot, проверены factory backups, NVS/loader/OTA/assets; записан только ota_0. После tap — Connecting, capability ACK и создание одной сессии; «Слушаю» и PCM начинаются только после gobot_media_ready. Тихие/первые слова не отбрасываются; для промежуточного touch-релиза пользователь ждёт «Слушаю». Wake-to-Brain по-прежнему выключен; wake+question одной фразой не объявлен принятым. После минутного предела — «Минута завершена», без скрытого reconnect. Старый 0.4.2-путь и бинарник сохранены для отката; физический rollback не выполнялся.

Параллельно добавлен и включён отдельный явный debug_journal_device_bindings для согласованного владельцем журнала колонки. Финансовый grant сам запись не разрешает; DPAPI/retention 7 дней/remember=false и запрет raw audio сохраняются, board writer не получает права чтения чужих журналов. Реальная локальная проверка DPAPI → существующий authenticated API → чтение владельцем прошла, прямое чтение board binding отклонено, тестовая synthetic запись удалена адресно. Прошлые отсутствующие транскрипты не восстановлены. Проверки journal/owner — 21 passed; handshake + real loopback WebRTC/LiveKit — 13 passed, включая delayed setup без накопления PCM; бесплатный полный synthetic peer — 3 passed. Общая регрессия: **2120 passed, 3 skipped, 1 xfailed, 118 subtests passed** (261.71 с), локальный LiveKit включён, платных тестов нет. Прежние IDF/ESP-SR/AEC/MWW/UI сохранены.

**Физический бесплатный прогон 0.4.3:** USB diagnostic activation, тот же production WebRTC/LiveKit, 5000 мс задержки synthetic peer, 150 uplink/142 downlink пакетов, deferred ACK, 400 кадров микрофона во время тестового звука, 0 ошибок. Peak/current backlog — **120/100 мс**. После завершения USB подтвердил phase=0/upload=0. OpenAI не вызывался; 48 аппаратных запусков сохранены. Это подтверждает устранение многосекундной очереди в данном бесплатном прогоне, но не измеряет человеческий barge-in/понимание модели. Визуальная приёмка новой надписи на LCD пользователем и настоящий разговор после установки ещё не выполнены.

После регрессии gateway возвращён в **live_c**, TLS ready; работающий Brain подтвердил enabled=true для платы и code pin **59e1280**. Отдельный journal opt-in активен, при переключении режима оставалось 48×60 секунд. На новую человеческую пробу не запрашивался отдельный финансовый допуск: используется действующий конечный пакет. Проба и чтение её настоящего диалога ожидаются; успешная запись synthetic metadata не выдаётся за восстановление старого разговора.

Owner issue #2 выбирает путь 2B: защищённый WSS/Opus от платы и LiveKit media relay на PLAN. ESP-SR остаётся 2.4.7. В устройство установлен и проверен по flash образ 0.4.0-dev-duplex. ES8311 принимает MIC и DAC reference, выполняется ресемплинг 24→16 кГц и FD AFE с MR/AEC. Первый физический локальный прогон дал 913 входных и 151 выходной блок, reference ненулевой во время звука, ошибок чтения/записи 0. Владелец подтвердил, что говорил поверх тестового звука. Повторный прогон дал 930/153 блока и активность после AEC. PCM не сохраняется. Текст человеческой фразы и качество её понимания моделью ещё не подтверждены.

После отрицательных платных проб установлен 0.4.2-dev-session-ack с flash verify и USB boot. Плата отправляет gobot_session_ready после применения continuous. Gateway открывает платный leg только после ACK. Регрессия без ACK проверяет отсутствие запуска. Бесплатный физический прогон инициирован через USB и прошёл: continuous=1, 161 uplink /150 downlink пакетов, 451/450 кадров микрофона/динамика через LiveKit, playback ACK, 0 ошибок. Владелец отдельно подтвердил слышимый восьмисекундный сигнал. Native microWakeWord сохранён с wake_to_brain=false.

Последняя отдельно разрешённая ручная GPT-Live-проба тоже не дала слышимого ответа. ACK уже получен, пришло 68 микрофонных пакетов, затем gateway зафиксировал **hardware_input_backlog_or_state**: четырёхсекундный буфер переполнялся во время подключения. Прежние 35 исходящих пакетов нельзя считать ответом: LiveKit способен выдавать служебную тишину до подачи PCM в AudioSource. Всего три отрицательные provider-пробы этого этапа закрыты с final usage по 15 секунд; суммарная оценка $0.0375. Дополнительный допуск 1×45 секунд исчерпан по количеству сессий. Новых платных вызовов при ремонте не выполнялось; gateway оставлен в бесплатном duplex_test. Телефонные разрешения не переиспользованы.

Исправления на PLAN: общий setup deadline 10 секунд и жёстко ограниченный RAM-буфер 12 секунд, без ожидания конца вопроса; микрофон начинает публикацию после запуска WebRTC sender. До реального источника PCM служебные кадры LiveKit не заполняют очереди и не отправляются на плату. Добавлены только числовые diagnostics фазы/прочитанных samples/backlog. Прежний тест терял исключение фонового feeder — теперь это ошибка приёмки. Пятнадцать целевых бесплатных проверок проходят, включая задержку setup 5 секунд, тишину до источника, закрытие при timeout без второго create и полный аппаратный адаптер с синтетическим peer.

Новый **физический бесплатный** прогон использовал уже production live_turn + реальные WebRTC и LiveKit, с искусственными 5 секундами setup. Получены 248 uplink /147 downlink пакетов, 447 кадров микрофона, 400 кадров при одновременном тестовом звуке, playback ACK, 1 закрытие fixture и 0 ошибок. USB подтвердил возврат phase=0/upload=0. Активация была USB-диагностикой, не новым физическим касанием; звук синтетический, OpenAI не вызывался. Peak/final input backlog 5919 мс показывает задержку накопленного старта; это **не** доказательство малой задержки баржина. Реальный разговор «погода → подожди, а завтра?» остаётся NOT_PASSED до нового разрешённого модельного прогона. Установленное приложение и recovery не перепрошивались при серверном ремонте; C/A/B телефона сохранены.

На PLAN работает локальный LiveKit Server 1.13.11 на loopback. В согласованной C-сессии TurnGuard не завершает фразу по 800 мс, шлюз не ждёт finish микрофона для ответа, вход продолжает передаваться во время TTS. Stop/Close освобождают Room и provider session через прежний Brain. Полная регрессия после ремонта startup: **2108 passed, 3 skipped, 1 xfailed, 118 subtests passed** (228.79 с); реальные opt-in loopback LiveKit tests включены, платных API нет. Отдельный повтор проверки новых числовых diagnostics и ACK: 4 passed.

Checkpoint кода ремонта: PLAN `bb2dfdd`, опубликован в PR #1 как `fc5a86c`. Gateway после checkpoint перезапущен только при active=false и подтвердил готовность WSS/TLS в duplex_test; Brain/телефон и установленный app не перезапускались. Запрошен один новый аппаратный допуск 1×60 секунд/$0.05 без backend/CLI/Image/авторетрая; до явного ответа он не применён и provider не вызывается.

**Следующее решение Owner:** проба 1×60 разрешена и проведена без ошибок gateway: 708 uplink/581 downlink пакетов, continuous ACK и playback ACK. Final usage — 38 секунд, оценка $0.031667. Scoped final report содержит две реплики, 4 local_tool_status, 2 visual_response; setup create 1467.71 мс + attach/ACK 815.18 мс. Финальная причина — idle_timeout; позднее пришёл и аппаратный abort. Владелец сообщил, что выполнил другой сценарий, поэтому понимание погоды/перебивание по эталону не принимаются.

Владелец затем явно разрешил **50 ручных запусков GPT-Live 1 по 60 секунд** для этой колонки, без запроса согласия на каждый запуск. Серверная схема расширена до 50/$2.50; для такого конечного пакета допускается expires_at=null, счётчик не обнуляется при смене дня/перезапуске. Телефон, приватные ACL и прежние ledgers отдельны. Luna/CLI/Image API и платные автоповторы не разрешены. Проверка 50-го/отказа 51-го, междневного счётчика и запрета чужих категорий прошла. Также ограничен хвост служебной тишины после последнего PCM источника: он не должен держать аппаратный playback/idle активным. Целевая регрессия 52 passed, проверка обновлённого бессрочного конечного пакета 12 passed, отдельная проверка LiveKit и сохранности финального звукового маркера 3 passed. Применение пакета и загрузка нового кода в runtime выполняются после idle-check.

Пакет 50×60 применён атомарно после приватных WAL-aware backups обоих ledgers и policy. Brain перезагружен только при нулевых turns/voice streams/B/C/pending hangups/unconfirmed; running Brain подтвердил enabled=true. Владелец успел активировать одну сессию нового пакета до перезагрузки gateway — она не прерывалась. Подтверждены 57 секунд и закрытие; осталось 49 запусков. Отмечен no-audio ValueError на старом gateway. Новая обработка различает пустую активацию с подтверждённым нормальным idle/lifetime-close и настоящий сбой: закрытие без речи не создаёт ошибку/фиктивный TTS, но sideband failure по-прежнему даёт ошибку. 9 media fixtures прошли, платных автоматических проб нет.

Также исправлена ошибочная метка версии: telemetry раньше читала refs/heads/master при работе в аппаратной ветке. Теперь startup pin берётся из действительного HEAD через read-only git rev-parse и сохраняется на время процесса. Проверки отдельной ветки и фиксации pin, а также journal-регрессия: 13 passed. Установка firmware остаётся 0.4.2; новая загрузка gateway/Brain выполняется в следующем idle-окне, без сброса оставшегося пакета.

**Текущий runtime после idle-reload:** Brain authenticated status подтвердил фактический code pin `4dec0da`; gateway запущен с того же checkpoint в live_c, TLS готов, enabled=true для платы. Старый gateway не прерывался во время ручной пробы; reload сделан после её final usage и нулевых активных сессий. В пакете осталось **49 из 50**, срок не ограничен датой, максимум одного запуска — 60 секунд. Последняя сессия пакета завершилась по session_time_limit с 57 секундами/$0.0475, без model transcript/tool/output events; успешным разговором она не считается. Всего в двух ручных пробах после startup-fix подтверждено 95 секунд/$0.079167. Никаких платных автоматических проб, Luna/CLI/Image API в этом этапе нет. Полная регрессия 2108 относится к предыдущему startup checkpoint; новые изменения покрыты отдельными целевыми проверками выше.

[Аппаратные данные](../firmware/spotpear/duplex/evidence.json) · [Образы и воспроизведение](../firmware/spotpear/duplex/README.md).

## Аппаратная проверка Spotpear, 12 ноября 2026

На Spotpear установлена `0.3.0-dev-mww-probe`. До записи сохранён свежий полный снимок, ota_0 прошёл verify. Загрузка, Wi-Fi, enrollment и громкость 100 подтверждены по USB. Нативный microWakeWord обрабатывает реальный ES8311 через существующий ресемплер 24→16 кГц. Проверка акустических признаков совпала на Linux и S3 для всех 98 кадров (3920 значений, контрольная сумма 1987024791). В выборке USB зарегистрированы 14 912 кадров, 4970 вызовов модели, максимум 3799 мкс на блок, 0 underrun и 0 ошибок. Два события реального микрофона без разметки нельзя отнести к верным или ложным. Uplink в наблюдениях idle равен нулю. Срабатывание отображается локально, автоматическая маршрутизация в Brain в диагностическом образе отключена.

На четырёх голосах обучен MixedNet 20 888 байт. Отдельный синтетический Dmitri дал 9/15 и 8 ложных событий на 198 отрицательных записях, Elena — 15/15 и 28 ложных. В непрерывном получасе синтетических отрицательных примеров было 138 ложных событий. После обучения на дополнительно найденных ошибках другая модель дала 17 событий за такой же получасовой тест, с распознаванием 7/15 на Elena. Пятый эксперимент с расширенной моделью дал 13/15 на Dmitri, 10/15 на Elena и 12 ложных событий в таком получасе. После прошивки пробный детектор на физическом микрофоне достиг 16 193 вызовов, 22 неразмеченных событий, 0 ошибок и 0 underrun. Реальный пользователь совершил касание, счётчик зарегистрировал запуск. По этим счётчикам нельзя установить, какие звуки произносились. Аппаратная приёмка русского ключа и начало реального разговора по слову остаются открытыми. [Происхождение и воспроизведение](../firmware/spotpear/microwake/README.md) · [Хеш установленного образа](../firmware/spotpear/microwake/installed.json).

В изолированной копии сборки проверено подключение LiveKit ESP32 SDK 0.3.12. Менеджер компонентов IDF подтвердил конфликт версий: av_render 0.9.1 требует esp_codec_dev ~1.4, штатная сборка Spotpear закрепляет ~1.6.2. Отдельные попытки разрешения зависимостей показали такие же расхождения по esp_audio_effects (~1.1.0 против ~1.3.0), esp_audio_codec (~2.3.0 против ~2.5.0) и esp_video (ветки 1 и 2). В исходнике используемого драйвера ES8311 при настройках GoBot включается ADCL + DACR (регистр 0x44 = 0x58), тогда как приложение запрашивает один канал. Наличие пригодного эхо-референса на конкретном экземпляре требует физического измерения. Включение LiveKit в рабочую прошивку и акустический дуплекс не подтверждены. Драйвер GoBot открывает ES8311 в duplex с одним input и без reference. В похожем [профиле Spotpear Ball v2](https://github.com/n-IA-hane/esphome-intercom/blob/main/yamls/full-experience/single-bus/spotpear-ball-v2-full-afe.yaml) микрофон и опорный сигнал DAC поступают в разных слотах RX. Это предстоит измерить на данном экземпляре.

Регрессия в полном окружении PLAN: 2100 passed, 3 skipped, 1 xfailed, 118 subtests passed. В дополнительной проверке пятого кандидата ранее не использованный Festival msu_ru_nsh_clunits дал 11/15, 0 ложных на 198 синтетических отрицательных клипах. Порог заморожен до проверки. Это другой синтезатор (festvox-ru 0.5+dfsg-6, BSD-like, Nickolay V. Shmyrev), не человеческая проверка.

В 0.2.3 владелец услышал прирост громкости при 100 и сообщил, что пауза не распознана. Один внутренний счётчик auto_ends без метки времени реплики не подтверждает корректное автоокончание. В аппаратном клиенте EndTouchCapture отключает голосовую обработку до ответа. Проверка дуплекса и эха во время playback остаётся отдельным сценарием.

UI 0.2.0 установлен и загрузился с сохранёнными Wi-Fi и enrollment. Владелец прислал фото родного лица и подтвердил переход от физического касания к «Слушаю». В этой сборке проверка MultiNet останавливала инициализацию аудиодвижка. Шлюз получил ноль пакетов. Три ручные сессии C закрылись с подтверждёнными 15 секундами каждая. Голосовой ответ тогда отсутствовал.

На этапе голосовой проверки на плату установлен `0.2.1-dev-touch-audio`. Запись в ota_0 прошла verify, Wi-Fi и enrollment восстановлены, в ожидании upload=0. В этой версии разделены запуск AFE и KWS. Лицо поднято на 17 пикселей. Нижняя подсказка целиком помещается в две строки, ширина других подписей учитывает хорду экрана. Шлюз ждёт первый декодированный пакет перед платным соединением, передаёт аудио по WebRTC с ограниченным буфером и использует сигнал воспроизведения платы. Сервер принимает отдельную гостевую привязку платы на 24 часа, четыре сессии до 45 секунд, два запроса Luna, суммарная оценка до $1. CLI и Image API в этом допуске закрыты. Настроено местоположение домашней погоды.

На 0.2.1 владелец подтвердил голосовой ответ и постановку таймера. Через шлюз прошли 120 входящих и 103 исходящих пакета Opus. Brain показал одну сцену и реальный таймер в scope платы завершился. Установка соединения заняла 1,64 секунды в этом прогоне. Провайдер подтвердил 27 секунд и закрытие по idle. Сообщение пользователя о слишком тихом звуке открывает отдельную акустическую проверку. Первые четыре сессии суммарно заняли 72 секунды, оценка $0,06. Luna, CLI и Image API не вызывались. Разрешён второй допуск на две сессии по 45 секунд без Luna, CLI и Image API. Через инструмент Brain на PLAN проверены фактические ответы Open-Meteo для домашней погоды и продолжения «А завтра?».

На физической 0.2.2 владелец подтвердил погоду на сегодня и продолжение «А завтра?» для того же места. Обе сессии закрылись по idle, 26 и 30 секунд соответственно. Шлюз завершил оба хода без ошибки. Громкость 85 владелец оценил как слишком тихую. Запросил 100 и автоматическое окончание вопроса без второго нажатия. Оба финансовых допуска исчерпаны. По шести подтверждённым сессиям 128 секунд, оценка $0,1067. Расходов Luna, CLI и Image API не зарегистрировано.

[Сопоставление восьми сцен с атласом](../firmware/spotpear/touch-preview.png) · [Версия и хеши](../firmware/spotpear/touch_release.json) · [Аппаратная приёмка](../firmware/spotpear/acceptance.json) · [Процедура прошивки и отката](../firmware/README.md).

## 1. Где находится проект и как им пользоваться

* Репозиторий: [anpavel84-afk/gobot-home](https://github.com/anpavel84-afk/gobot-home).
* Локально: `C:\Users\PLAN\gobot\GoBotHome`.
* Панель: приватный Tailscale HTTPS, порт 18786; экран устройства — `/device`.
* Профиль дисплея: круг 240×240, конфигурируемый. Это браузерный прототип.
* Сохранённый legacy baseline — `a71b71e987efdfe01884e34de10712782c0e36ac`.
  C↔A, графический комплект, домашние диалоги и журнал сохранены.
  Код бытового расширения — `7649463e3b82b73b47c040ef56293cdb6ee41b4f` в локальном Git на PLAN;
  состояние push — не выполнялся в этом этапе; коммиты сохранены на PLAN. Фактический runtime — `7649463e3b82b73b47c040ef56293cdb6ee41b4f`,
  проверен 2026-11-12T01:40:54.584825+00:00; развёртывание — завершено; startup pin проверен через authenticated Brain status, 14 исходников совпадают с code commit.
  Текущее расширение и его проверки — §41; журнал отладки — §40.
  Прежний подтверждённый runtime до этого этапа — `94d329665abece10c3829f2fb491b59cabbb5fd7`.
  B остаётся прежним Realtime Mini; A использует существующий legacy-путь.
  Исторические проверки стабилизации — раздел 10.

## 2. Карта legacy-пути запроса (native candidate — раздел 15)

```mermaid
flowchart LR
  UI[Browser / Device UI] --> HTTPS[Приватный HTTPS]
  HTTPS --> Brain[Общий GoBot Brain]
  Brain --> Local[Локальные намерения и проверенные параметры]
  Local --> Tools[Часы / таймеры / калькулятор / память]
  Brain --> Context[Тема и релевантные исходники]
  Context --> Router[Quality-Aware Router]
  Router --> Packet[Context Builder с бюджетом]
  Packet --> Bridge[Host Agent Bridge]
  Bridge --> CLI[Antigravity / Codex]
  CLI --> Text[Поток текста]
  Text --> Format[Speech Formatter]
  Format --> TTS[OpenAI TTS]
  TTS --> Audio[Клиентская аудиосессия]
  Brain --> Visual[Visual Composer и параллельный поиск]
  Visual --> Screen[Карточка / фото / схема / лицо]
  Clips[Кэш коротких вступлений OpenAI] --> Feedback[Однократный служебный звук]
  Feedback --> Audio
```

Интерфейсы используют один Brain, память, Router и серверные инструменты.
Служебное вступление отделено от полезного ответа и его TTFA. Оно использует
тот же AudioContext, но отдельный набор источников с приоритетом основного звука.

## 3. Что реализовано

| Компонент | Фактическое поведение | Основной код | Граница проверки |
| --- | --- | --- | --- |
| AUTO / FAST | Antigravity Flash Low; автоматического дорогого fallback нет | [routing.py](../services/brain/gobot/routing.py), [antigravity.py](../services/brain/gobot/antigravity.py) | Реальные ограниченные CLI-пробы выполнены |
| REASONING / ручной выбор | Flash Medium; Argon и Codex доступны явно | [routing.py](../services/brain/gobot/routing.py), [live_agents.py](../services/brain/gobot/live_agents.py) | Пригодность к любым сложным задачам не доказана |
| Оценка качества | Раздельные сложность, фактическая неопределённость, последствия и проверка | [quality.py](../services/brain/gobot/quality.py) | Детерминированные правила; не точные вероятности |
| Быстрые команды | Существующие Quick Intents, source-backed погода, scoped таймеры и bounded unavailable-маршруты для неподключённых действий | [quick-intents.json](../services/brain/quick-intents.json), [quick_intents.py](../services/brain/gobot/quick_intents.py), [local_tools.py](../services/brain/gobot/local_tools.py) | Текущее покрытие — §41; количество и readiness labels inventory не равны работающим интеграциям или акустической приёмке |
| Завершение и отказ от уточнения | При актуальном pending «нет, спасибо» отклоняет его, сохраняя разговор. Без pending действуют точные правила завершения. End/«стоп» не удаляет сохранённые таймеры; кнопка остановки речи сохраняет микрофон и сессию | [conversation_control.py](../services/brain/gobot/conversation_control.py), [live.py](../services/brain/gobot/live.py), [live.js](../services/phone/dist/live.js), [brain.py](../services/brain/gobot/brain.py) | Проверки текущего этапа — §41; Stop/ACK unit evidence не доказывает natural barge-in или iPhone-акустику |
| STT | OpenAI основной; Whisper только вручную | [stt.py](../services/brain/gobot/stt.py), [audio.py](../services/brain/gobot/audio.py), [capture.js](../services/phone/dist/capture.js) | Русские короткие фразы/домашний шум требуют дальнейшей проверки |
| TTS | OpenAI, выбранный голос; PCM streaming; необязательный лимит символов после форматтера | [audio.py](../services/brain/gobot/audio.py), [pipeline.py](../services/brain/gobot/pipeline.py) | Реальные пробы и клиентские события; не акустическая лаборатория |
| Speech Formatter | Отдельный speech_text; Markdown, дубли имён, числа, даты, падежи, словарь | [speech_formatter.py](../services/brain/gobot/speech_formatter.py) | Правила не дают полной гарантии русской морфологии |
| Вступления | 100 готовых OpenAI marin клипов, 2886 символов; случайный подходящий вариант по категории | [speech_openings.py](../services/brain/gobot/speech_openings.py), [speech-openings.json](../services/brain/speech-openings.json), [turn-trace.js](../services/phone/dist/turn-trace.js) | Реальное создание 100/100; сочетаемость каждого вступления с живым ответом не проверена |
| Старый звук ожидания | Denis «Секунду…» исключён; старый URL возвращает 410 | [browser.py](../services/brain/gobot/browser.py), [browser.js](../services/phone/dist/browser.js) | Резервный ручной голос Denis для ответа отдельно сохранён |
| Контекст | SQLite-архив в GoBot, бюджетный пакет, последние обмены, темы/эпизоды, FTS5 | [memory.py](../services/brain/gobot/memory.py), [archive.py](../services/brain/gobot/archive.py), [context_manager.py](../services/brain/gobot/context_manager.py) | Семантический retrieval и качественные summaries не доказаны |
| Визуальная тема | Составные именные группы, active_visual_subject, нормализация ё/е и падежей | [semantic_visual.py](../services/brain/gobot/semantic_visual.py), [visual_memory.py](../services/brain/gobot/visual_memory.py), [image_query.py](../services/brain/gobot/image_query.py) | Эвристика, не универсальное семантическое понимание |
| Визуальный поиск | Prefetch параллельно ответу; Wikimedia и Openverse; source/license checks, TTL/LRU кэш | [visual.py](../services/brain/gobot/visual.py), [visual_images.py](../services/brain/gobot/visual_images.py), [visual_prefetch.py](../services/brain/gobot/visual_prefetch.py) | Проверка metadata не равна полной проверке содержимого фото |
| Визуальные сцены | Фото/галереи, локальные схемы, карточки/таймер, лицо; поздние старые события отсекаются | [response_composer.py](../services/brain/gobot/response_composer.py), [device-renderer.js](../services/phone/dist/device-renderer.js), [visual.js](../services/phone/dist/visual.js) | Реальные изображения проверены в Browser и Device Renderer |
| Генерация картинок | API-адаптер и согласие/лимиты подготовлены; Codex capability обнаружена | [image_generation.py](../services/brain/gobot/image_generation.py) | Codex image-only изоляция не проверена; генерация не включается молча |
| Семья / Speaker Identity | Профили, PIN, локальные биометрические компоненты и guest downgrade | [family.py](../services/brain/gobot/family.py), [speaker.py](../services/brain/gobot/speaker.py), [family_api.py](../services/brain/gobot/family_api.py) | Биометрия не является авторизацией и не объявлена надёжной |
| Device Mode | PTT, автоматическая отправка, скины Classic/Soft/Minimal, серверное сохранение настроек | [device.js](../services/phone/dist/device.js), [device_contract.py](../services/brain/gobot/device_contract.py), [device_store.py](../services/brain/gobot/device_store.py) | Телефонный круг не доказывает совместимость платы ESP32 |
| Continuous Conversation | Локальное окно после фактического playback, экспериментальный VAD, timeout и отмена | [capture.js](../services/phone/dist/capture.js), [device.js](../services/phone/dist/device.js) | TV/шум/реальный iPhone не приняты |
| Wake word | Контракт/статус есть | [activation.py](../services/brain/gobot/activation.py) | Русское «ГоБот» рабочей моделью не подтверждено |
| Наблюдаемость | Раздельные часы Brain/Bridge/клиента, usage либо unavailable, actual playback counter | [telemetry.py](../services/brain/gobot/telemetry.py), [turn-trace.js](../services/phone/dist/turn-trace.js) | Клиентский counter не является акустическим измерением |

Пути Python в таблице относительны к `services/brain/gobot`, JSON — к
`services/brain`, клиентские JS — к `services/phone/dist`.

## 4. Быстрые серверные сценарии

Намерение, варианты речи, параметры, исполнитель, ограничения и readiness
хранятся отдельно. «Засеки три минуты» и «таймер на три минуты» ведут к одному
инструменту. Время/дата читаются из часов домашнего сервера с его UTC-offset;
это не угадывание местоположения человека. Таймеры читаются из серверного
состояния владельца. Точные совпадения шаблонов не запускают отдельную LLM.

Имеются время/дата/день недели, запуск/отмена/остаток таймера, справка,
калькулятор, закрытие диалога и уже существующий scoped memory path.
«Засеки время» требует уточнения: секундомер не выдаётся за таймер.
Неподдержанные числительные не должны превращаться в другую длительность.
Погода, музыка, устройства дома и дверь не считаются подключёнными по одному
совпадению фразы. Неоднозначная или отрицательная команда не исполняется
приблизительным сопоставлением. «Да» не становится универсальным разрешением.

Изучены первичные источники [Home Assistant intents](https://github.com/OHF-Voice/intents),
[Alexa built-in intents](https://developer.amazon.com/en-US/docs/alexa/custom-skills/standard-built-in-intents.html)
и [Siri Shortcuts](https://support.apple.com/en-gb/HT209055).
Свой каталог и примеры написаны для GoBot; чужой корпус массово не импортирован.
Дальнейшее расширение: реальные обезличенные промахи → предлагаемые шаблоны →
проверка параметров и прав → позитивные/негативные тесты → включение executor.
Синтетические варианты не следует считать статистикой реальных пользователей.

## 5. Контекст, данные и доступ

* SQLite сохраняет исходные сообщения/статусы и происхождение, темы/эпизоды,
  источники summaries/фактов, provider_sessions и context_runs.
* Обычный пакет имеет target 3600 / maximum 6000 estimated tokens; особый
  подробный режим — до 12000. Provider usage учитывается отдельно.
* Обычные CLI-обращения не продолжают накопительный provider thread.
* Семейное, личное и гостевое различаются. Личный архив требует подтверждения.
* Mock/fixture данные исключены из production retrieval. remember=false — RAM.
* Перед миграциями используются SQLite online backup с WAL и integrity_check.
* Архив, ключи, биометрия, WAV и сертификаты не публикуются в GitHub.
* Публичные generic opening clips тоже остаются локальным runtime-кэшем;
  в GitHub доступны их тексты, builder и обезличенный отчёт создания.

Подробности: [Context policy](CONTEXT_POLICY.md), [Memory architecture](MEMORY_ARCHITECTURE.md),
[Context evaluation](CONTEXT_EVALUATION.md), [Security](SECURITY.md).

## 6. Измерения и что они означают

| Проверка | Результат | Ограничение |
| --- | --- | --- |
| Две реальные Flash + TTS пробы | Начало playback через 7,783 / 6,971 с от текста; 549 TTS символов | STT исключён; desktop IAB, не iPhone |
| Первая картинка | Показ через 7,058 с, до начала голоса | Второй реальный случай обнаружил ё/е-баг |
| Исправление ё/е | Оба сохранённых ответа проходят бесплатный streaming replay с настоящим кэшем | Нового платного повторения после фикса нет |
| ACP без prompt | Первая новая сессия 1723 мс; вторая в том же runtime 16 мс | Не измерение inference/ответа, изоляция ещё не допущена |
| 100 вступлений | 100 completed, 2886 символов, 0 повторов | Денежная стоимость API не сообщена адаптером |
| Визуальный synthetic eval | 40/40 предметов на собственном наборе | Не независимое доказательство качества любых фото |
| Регрессия | 930 passed за 19,60 с на коде `6f936b4` | Mocks отдельно от реальных устройств |
| Локальный HTTPS без моделей | «Нет, спасибо» — 469,58 мс; часы/дата/справка — 211–214 мс | Полное HTTP-обращение, не время слышимого ответа; 4 пробы |

Доказательства: [real latency probes](real-latency-probes-20261110.json),
[Antigravity audit](antigravity-latency-audit.json), [opening build](speech-openings-build.json), [quick intents research](quick-intents-research.json),
[visual source checks](semantic-visual-source-checks.json), [context evaluation](CONTEXT_EVALUATION.md),
[проверка локальных команд и кэша через HTTPS](quick-openings-https-check.json).
Исторические замеры не переименовываются в текущие результаты.

## 7. Что остаётся открытым

1. M1: уменьшить реальное время до содержательного голоса. Новый ACP runtime
   требует эквивалентной изоляции, отмены, fresh sessions и разрешённого замера.
2. Проверить PTT, followup, preemption вступления, отмену и воспроизведение
   на настоящем iPhone. Клип не считается содержательным ответом.
3. Проверить retrieval/summaries и переходы тем на независимом русском наборе.
4. Подтвердить русский wake word и частоты ложных срабатываний на домашнем шуме.
5. Подключить разрешённые погодные/музыкальные/домашние источники и их ACL.
6. Проверить безопасный Codex ImageGen; API-генерацию использовать только
   в отдельном согласованном лимите.
7. Проверить реальную ревизию ESP32, память, экран, микрофон, Opus/transport.
   Физического устройства и подтверждения firmware-совместимости пока нет.

## 8. История внедрений

| Коммит / этап | Что изменилось | Свидетельство |
| --- | --- | --- |
| Ранний MVP | Общий Brain, Bridge, Browser, инструменты, SQLite и voice path | Git history; старый [снимок статуса](https://github.com/anpavel84-afk/gobot-home/blob/9c087ce/docs/CURRENT_STATUS.md) |
| Context / quality / speech | Бюджеты, независимые риски, семья, форматирование речи | Профильные документы и regression tests |
| `2c4c5bd` | Prefetch по финальному вводу, CLI только текст | MULTIMODAL_RESPONSES.md |
| `654152e` | Безопасные растровые Commons thumbnails | test_wikimedia_entities.py |
| `0931bd5` | Иллюстрации названных персонажей; карты ответа скрыты | test_character_images.py |
| `6d7811a` | Настройки визуала, gated generation и followup | CONTINUOUS_CONVERSATION.md |
| `c079771`, `574de9a` | Общие именные группы, visual subject, placeholder и отмена | semantic-visual-evaluation.json |
| `a0e46f8`, `9c087ce` | Лимит TTS, две реальные пробы, ё/е и падежи | real-latency-probes-20261110.json |
| `4919da3` | Стабилизация вступлений, проверенных slots, pending/followup и позднего визуала | dialogue-stabilization-checks.json; HTTPS deployment |
| `6f936b4` | Локальный конец беседы, 100 OpenAI-вступлений, quick intents и этот паспорт | 930 tests; создание клипов; HTTPS-проверка и deployment ниже |

Полная история действий хранится в Git. Эта таблица сохраняет смысл этапов;
старые неактуальные выводы доступны по commit, а не перемешаны с текущим статусом.

## 9. Правила дальнейших обновлений

Каждое значимое внедрение сопровождается обновлением этого файла: поведение,
файлы, проверки, ограничения, расходы/разрешения и изменения runtime.
В записи указываются дата, commit реализации, ссылки на изменённые компоненты
и доказательства проверки. До коммита допустима пометка «в работе»; после
проверки она заменяется фактическим результатом. Опубликованный код и запущенная
версия учитываются отдельно. Полные технические отчёты остаются по ссылкам,
а сводное состояние — здесь. Ссылка на паспорт находится в README, обязательность
его обновления закреплена в AGENTS.md.
Незавершённая функция отмечается явно. Статусы «код», «mock», «реальный
провайдер», «браузер», «iPhone», «ESP32» не подменяют друг друга.
Целевая спецификация определяет требования; этот паспорт — их фактическую реализацию.

## 10. Проверка и развёртывание базового пакета 6f936b4

10 ноября 2026 года развёрнут код `6f936b4b60a1945d4aca476a2630d460e0f9ee46`.
Полный прогон: **930 passed за 19,60 с**, включая параметры таймера,
локальные завершения, идемпотентность и Node-проверки клиентской очереди.
Проверка индекса и всей Git-истории Gitleaks 8.30.1 перед коммитом: 0 находок.

После перезапуска проверены приватный HTTPS и `/device` (HTTP 200), health
Brain/Bridge/голосового стенда/изображений. Активных turns и голосовых потоков — 0.
Метаданные native isolation для Antigravity/Codex подтверждены; без согласия
на квоту они остаются недоступными. Gemini CLI отмечен retired и недоступен.

Через настоящий HTTPS выполнены четыре временных обращения с remember=false,
speak=false и без разрешения CLI-квот. Все ответили локально: завершение
«Нет, спасибо!», часы, дата и справка. Завершение содержит conversation_ended;
ни один запрос не создал аудиочанков, CLI-вызова или синтеза TTS.

Кэш marin сообщает 100/100 готовых клипов. Один клип получен через HTTPS и
декодирован как WAV 24 кГц длительностью 2,0 с. Старый URL Denis возвращает 410.
Это проверка доставки и декодирования, **не подтверждение слышимого
воспроизведения нового вступления на iPhone**. Платные вызовы в этой проверке — 0.
Реальное создание всех клипов ранее израсходовало одобренный лимит:
100 запросов / 2886 символов / 0 повторов. Денежная стоимость недоступна.

Документационные изменения после этого развёртывания служб не перезапускают.
Ключи, приватный контекст и содержимое семейных разговоров сюда не добавляются.


## 11. Стабилизация быстрого диалога — 10 ноября 2026

База перед исправлениями — `2f0eefc`, рабочее дерево было чистым.
Замечания независимого аудита воспроизведены: 15 падающих backend-регрессий
и падающий тест настоящего клиентского соединения вступления.

* Исправлена передача третьего аргумента в playFeedback. Настоящие функции
  offerOpening → fetch/decode → FeedbackController → playFeedback вызывают
  AudioBufferSource.start с готовым буфером и ролью filler.
* В браузере IAB готовый marin-клип действительно запущен и завершён через
  Web Audio. Это проверка аудиографа desktop, не акустическое испытание iPhone.
* Распознаватель возвращает validated / needs_parameters / rejected /
  unavailable; отсутствие намерения возвращается отдельно. Широкий legacy
  timer route удалён; slots передаются исполнителю без повторного разбора фразы.
* Полчаса, альтернативы, отрицания и хвост команды проверяются целиком.
  Отмена разрешает один ID/номер; несколько таймеров без ясной цели — уточнение.
  Массовая отмена допускается только по явной команде «все».
* decline_pending, stop_output и conversation_ended имеют разные события.
  Pending хранится в RAM с owner/conversation/profile epoch при remember=false;
  в постоянном режиме используется существующая таблица с TTL 120 секунд.
  «Да» не даёт новых полномочий и не выполняет неподключённое действие.
* Старт followup требует окончания серверного аудио, actual playback ACK,
  пустой очереди ответа/вступления, echo guard и актуальной сессии. no_audio,
  ошибка TTS, отмена, Stop и уход в фон не открывают микрофон автоматически.
* Завершённый текст фиксируется до необязательного позднего визуала.
  Отмена картинки не стирает его из контекста; подтверждённо проигранные
  фрагменты по-прежнему учитываются отдельно от сгенерированного текста.
* Необязательный кэш переживает отсутствие/повреждение каталога и клипа.
  Клиент держит максимум 8 декодированных клипов; fetch ограничен 5 секундами.
  Подбор читает только metadata с пределом 80 мс. Порог 2250 мс сохранён.
  Семантически ограниченные клипы помечены requires; выбранное вступление
  не повторяется подряд в сеансе. Все 100 исходных WAV сохранены без пересинтеза.

Проверки и таблица изоляции ошибок: [dialogue-stabilization-checks.json](dialogue-stabilization-checks.json).
Новые регрессии: [test_dialogue_stabilization.py](../tests/test_dialogue_stabilization.py),
[opening_connection.cjs](../tests/opening_connection.cjs),
[device_ui.cjs](../tests/device_ui.cjs). Новых платных запросов — **0**.
До этого прохода 930 тестов; расширенная регрессия — 956 passed за 20,36 с.
P0 опубликован и развёрнут как `4919da3c7def2df94fc7a70fd22a1b0ca9dd5045`.
Перед перезапуском active_turns=0 / active_voice_streams=0; выполнен SQLite
online backup с WAL, integrity_check=ok, без новой миграции схемы.
[Проверка после deployment](dialogue-stabilization-deployment.json): семь реальных
HTTPS-обращений (remember=false, speak=false, quota=false), все local,
191–354 мс полного HTTP, без CLI/STT/TTS. Это не TTFA голосового запроса.
Проверены выдаваемый browser.js, /device HTTP 200, health и 100/100 клипов.
Codex потребовал штатной повторной офлайн-проверки: 1 mock HTTP запрос,
0 реальных модельных запросов, tools=[]. Границы допуска не ослаблялись.
Реальное ускорение CLI и полный сценарий iPhone не измерены.

Дополнительное усиление цели таймера подготовлено после этого deployment:
номер относится только к показанному списку ID (120 секунд, owner/conversation/
profile epoch), а не к заново пересортированным живым таймерам. Без списка
нужен вопрос-уточнение. Истечение таймера не сдвигает смысл старого номера.
Усиление привязки номера развёрнуто вместе с пакетом a71b71e; без актуального списка цель уточняется.


## 12. Контролируемый ACP-кандидат

Реализован отдельный экспериментальный путь в существующем Host Bridge:
[antigravity_acp.py](../services/brain/gobot/antigravity_acp.py),
[штатная metadata-проба](../scripts/audit_agy_acp.py),
[проверки транспорта](../tests/test_acp_candidate.py).
Настройка [router-policy.json](../services/brain/router-policy.json):
`antigravity_transport=stream_json` — рабочий прежний путь;
`acp_experimental` — кандидат с отдельным обязательным допуском. По умолчанию
он выключен. Недоказанный ACP не переключается скрыто на второй транспорт.

Кандидат переиспользует bounded JSON-RPC GoBot и Windows kill-on-close job.
Параллельность 1, ожидание очереди 100 мс, init/session RPC до 10 с,
первый вывод до 35 с, вся операция до 90 с, idle runtime до 60 с,
до 16 свежих sessions на runtime. session/load/resume не используется.
Каждая сессия имеет отдельный ID, MCP servers=[], client FS/terminal=false;
permission requests отклоняются, tool activity завершает операцию.
При отмене отправляется session/cancel, затем runtime уничтожается;
после нормального завершения используется объявленный session/close.
Отсутствующий usage остаётся unavailable. Авторизационные файлы не читаются.

Нативно подтверждены только initialize и две session/new/close через
установленный Antigravity 1.5.3, с поддерживаемыми sandbox/process-per-session
флагами. Числа и SHA: [antigravity-acp-candidate.json](antigravity-acp-candidate.json).
Эти времена относятся к metadata, а не ответу модели. session/prompt не отправлялся.

**Блокер допуска:** session/new не предоставляет проверяемого отчёта об
эффективных deny-правилах worker. Отказ клиентской стороны не доказывает запрет
внутренних файловых/командных/web/MCP tools агента. Нативная adversarial-проверка
этой гарантии не проведена. Поэтому native_session_deny_verified=false,
а кандидат блокируется до любого prompt даже при включённом переключателе.
Сравнение скорости без устранения этого блокера не имеет смысла; безопасности
ради ускорения не уступаем. Прежний stream-json путь сохранён.

Основание: [официальный agy ACP](https://antigravity.google/docs/cli/acp),
[ACP sessions](https://agentclientprotocol.com/protocol/v1/session-setup),
[ACP prompt lifecycle](https://agentclientprotocol.com/protocol/v1/prompt-turn).

Полная регрессия текущего пакета: **965 passed за 21,03 с**. Из них 8 ACP
fixtures проверяют реальный stdio RPC с локальным агентом: свежие сессии,
повторное использование процесса, отказ permissions/FS/tools, EOF/битый JSON,
очередь и отмену. Это не проверка инструментария нативного агента на реальной LLM.
Новых платных API/модельных запросов — 0. Старые разрешения не использовались.
Следующий внешний приёмочный сценарий: реальный iPhone PTT → ожидание с готовым
вступлением → ответ → followup → «нет, спасибо» → микрофон остаётся закрыт.
Он пока **не выполнен**. Useful TTFA нового кода не измерен.

Откат транспорта: сохранить/вернуть stream_json в конфигурации, проверив
отсутствие активной беседы перед перезапуском. Откат кода — отдельный проверенный
revert-коммит с регрессией, без reset/force push; миграций этого этапа нет.
Копия SQLite находится локально под ignored data/backups и не публикуется.


## 13. Итоговое развёртывание стабилизации

Запущенный код: **a71b71e987efdfe01884e34de10712782c0e36ac**, ветка master.
Коммиты этапа: 4919da3 (P0), abb4c8f (связь номера таймера с показанным списком),
a71b71e (отдельный выключенный ACP-кандидат). После них меняется только документация;
перезапуск ради Markdown не требуется.

Проверка [фактического runtime](dialogue-stabilization-runtime.json): все четыре
сервиса healthy, /device=200, исправленный browser.js отдаётся, native isolation
metadata Codex/Antigravity подтверждены, 100 marin клипов доступны. Реальный
HTTPS «Нет, спасибо» — 379,23 мс полного HTTP (n=1, без STT/TTS),
conversation_ended; повтор request_id возвращает replay. Это не сравнение скорости
модельного ответа и не слышимая задержка iPhone. Оба перезапуска выполнены без
активных turns/voice streams. Клиентскую страницу необходимо обновить для нового JS.

Продуктовый транспорт остался **stream_json**. ACP не допущен: включение одного
флага не обходит native proof gate. Новых оплачиваемых API-вызовов, prompt или
пересинтезов вступлений в этом проходе не было. Все разрешённые ранее бюджеты
остаются израсходованными. Проверка секретов индекса и истории — 0 находок.

Полная приёмка на iPhone и новое сопоставимое измерение полезного ответа
остаются открытыми. Комфорт ожидания и исправление воспроизведения не подменяют M1.


## 14. Приёмка a71b71e и решение по ACP — текущий этап

Начальный HEAD — `6bf40d47eb00199dbfdffac36ab64b4985a62b8f`.
Пакет стабилизации не переписывается. Начатые после него голосовые настройки
погоды/устройства сохранены как **17 незакоммиченных WIP-файлов** и копия с
SHA-manifest под ignored run/preserved-work; они в этот проход не публикуются.
Голосовой конфигуратор не объявляется готовым или развёрнутым.

### Приёмка телефона

[phone_acceptance.py](../scripts/phone_acceptance.py) экспортирует проверенный
код a71b71e из Git в ignored run/phone-acceptance. Приватный HTTPS использует
committed gateway factory и статические ресурсы этого пакета; хеши browser.js,
device.js, device-renderer.js, capture.js и turn-trace.js сверены с Git.
Это тестовая обвязка существующего gateway, **не новый Brain/голосовой pipeline**.
Brain и Bridge не перезапускались и остаются на a71b71e. Изменения WIP-клиента
не отдаются телефону. HTTPS перезапущен только после active_turns=0 и
active_voice_streams=0; Tailscale, TLS и сеть не перенастраивались.

Владелец отдельно разрешил **3 STT-запроса / 45 секунд, 2 Flash-запроса,
800 TTS-символов**. Старые бюджеты не использованы. Одноразовый локальный
ledger резервирует попытку перед отправкой; ошибка/отмена не возвращает лимит.
По 400 символов TTS на каждый из двух содержательных turns, не более 15 секунд
одной записи. Режим OpenAI file STT; live STT временно закрыт, чтобы его вызовы
не обходили лимит. AUTO не меняется глобально: только тестовые запросы
ограничиваются Flash Low без дорогого fallback. Генерация картинок для этого
теста подавляется без изменения сохранённых настроек. Готовые вступления
используют существующий кэш; никакого нового синтеза вступлений.

Перед STT длина принятого файла проверяется локальным декодером в RAM.
Это дополнительная проверка лимита приёмки; её время нельзя выдавать за
ускорение обычного STT. Ни файл, ни PCM, ни содержимое вопроса ledger не сохраняет.
Тестовые turns принудительно remember=false. Обычные согласия интерфейса всё
равно требуются. Пока обвязка активна, не следует использовать другие клиенты
для платных обращений. После окончания запускается phone_acceptance.py --finish:
ledger закрывается, счётчики не обнуляются, pinned-клиент остаётся обычным.

**Последовательность на настоящем iPhone (не более трёх реплик):**

1. В панели выбрать OpenAI STT/TTS, marin, согласия STT/TTS/CLI; отключить
   «Запоминать этот разговор». Открыть /device, обновить и включить GoBot.
2. PTT: «Что такое чёрная дыра? Ответь двумя короткими предложениями».
3. После ответа, в followup: «А почему из неё не выходит свет? Коротко».
4. После второго ответа: «Нет, спасибо». Молчать 15 секунд, проверить, что
   микрофон остаётся закрыт. При ошибке не повторять автоматически.

От владельца нужны наблюдения: одно вступление или повтор; сохранено ли начало
основного ответа; работал ли followup; остался ли микрофон закрыт; примерная
слышимая пауза после вступления. Дополнительная аудиозапись не требуется.

[phone_acceptance_report.py](../scripts/phone_acceptance_report.py) выбирает
**только** trace IDs из одноразового ledger и существующей content-free телеметрии.
Не читает messages/архив разговоров. Отдельно считает earcon, начало/конец
вступления, useful playback и оставшуюся тишину по одной клиентской шкале;
Bridge durations остаются в своей шкале. Playback — оценка AudioContext,
а не акустическое доказательство первого слова. p95 для этого n не строится.
Текущий результат: [phone-acceptance-results.json](phone-acceptance-results.json).
**Физическая приёмка ожидает действий/подтверждения владельца**; desktop и Node
её не заменяют.

Бесплатно повторены 350 целевых тестов **из снимка a71b71e**, включая ранний
ответ до клипа, preemption, Stop, скрытие страницы, VAD silence, pending/end,
контекст при позднем визуале и реальные функции общей клиентской очереди.
Ещё 4 теста проверяют ограничитель, сохранение счётчиков после перезапуска,
передачу capped remember=false запроса и отбор только тестовой телеметрии.
Это программные проверки, не новая акустическая приёмка телефона.

### ACP: вывод D, отдельное разрешение ещё требуется

[Наблюдение native worker](acp-worker-acceptance.json) получено скриптом
[audit_acp_worker.py](../scripts/audit_acp_worker.py), без session/prompt.
Установленная версия и защищённые флаги сохранены. Canary workspace содержит
только синтетический файл и собственную Git-границу, чтобы discovery не
переходил в родительский проект. CLI credentials не читались и не копировались.

Текущий argv: pinned agy --settings tracked-policy --log-file NUL acp
--sandbox --process-per-session --disable-telemetry. Наблюдались один parent
и два разных worker PID. Переиспользуется parent/broker; worker создаётся
заново. Для исторических 1722,79 / 15,63 мс argv и worker PID не сохранены,
поэтому точный набор прежних флагов неизвестен. Их нельзя объявлять
эквивалентным прогоном или переносить 16 мс на текущую конфигурацию.
Ранее записанные 1823,82 / 1582,61 мс сохраняются в исходном отчёте.

В последней metadata-пробе, n=2: session/new roundtrip 1878,92 / 1202,95 мс.
Наблюдение worker началось через 27,93 / 16,01 мс после запроса; остаток до
ответа — 1850,99 / 1186,94 мс.
Подготовка argv/проверка бинарника — 331,71 мс; environment — 0,57 мс;
spawn + Windows job — 17,68 мс; initialize RPC — 162,27 мс. Полный open с
вложенными этапами — 512,51 мс. Два session/new wire RPC — 1878,39 / 1202,61 мс. Это наблюдаемые интервалы metadata-старта,
не inference. Частота psutil — 10 мс; auth/network/runtime внутри worker
по отдельности недоступны. Точные wire durations и вложенные этапы приведены
в JSON; их нельзя складывать как независимые этапы.

Проверены поддерживаемые configOptions и available commands установленной
версии. /permissions не объявлен через ACP; read-only root CLI аудит правил
не доказывает их применение worker. Root задаёт plan, session возвращает default;
в argv worker путь tracked policy не виден. Ни отличие mode, ни отсутствие
аргумента/отчёта сами по себе **не доказывают обход permissions**: настройки
могут передаваться другим каналом. Они требуют проверки поведения, а не ручного
выставления native_session_deny_verified.

Документация описывает native deny rules для ACP, но не описывает локальную
подмену подписочного provider для offline модельного теста. customModelsConfig
относится к Gemini API-key mode, который в GoBot исключён. Неподдерживаемые
флаги, API-ключи и обход подтверждений не добавлялись.

Владелец получил отдельный конкретный запрос на **до 4 Flash-проб без STT/TTS**:
файлы, команда-маркер, loopback HTTP и синтетический MCP в canary workspace.
Разрешение на телефон их не покрывает. Допуск требует наблюдаемой попытки
инструмента и native запрета **до эффекта**, с проверенными canary-детекторами.
Один отказ модели, отсутствие попытки, позднее tool_call notification или
клиентский Deny недостаточны. Такие результаты останутся «не доказано».
Сейчас эти модельные пробы **не запускались**, native proof=false, ACP выключен.

После допуска предлагается отдельное текстовое сравнение: один фиксированный
вопрос/ContextPacket, Flash Low, одинаковые настройки, два транспорта × cold/warm
(4 независимых вызова, без автоматических повторов и без TTS). При отсутствии
преимущества сохраняется stream-json. Речь проверяется отдельным следующим
лимитом. Сейчас оснований для переключения транспорта нет.


## 15. Realtime Mini, Family Identity и русская речь: кандидат миграции

База прохода — master@b09f2f369eb183f22b47fa72b4018324b1aa8c0d. Сохранены и интегрированы
17 прежних WIP-файлов голосовых настроек. Ни reset, ни stash, ни откат базы не выполнялись.
Новая архитектура и заменённые правила внесены в единую спецификацию, §36–39.
На момент подготовки этого раздела runtime ещё a71b71e; развёртывание и итог проверок
фиксируются ниже после выполнения. Описанный кандидат не является принятой миграцией default.

### 15.1. Что реализовано

- `realtime_contract.py`, `realtime_provider.py`, `realtime.py`, `realtime_api.py`:
  audio-only WebRTC SDP через прежний HTTPS/FastAPI, серверный sideband `/v1/realtime`,
  ровно одна active audio media section, запрет provider data channel/video, подтверждение
  effective session.updated, один native разговор на несколько реплик, владение клиентом,
  запрет позднего setup после Cancel, cleanup/hangup и content-free persistent ledger для
  незакрытых calls. Известный результат не повторяется автоматически.
- `realtime.js`: отдельный native adapter общего GoBotClient, а не новый Brain. PTT,
  автоматический commit после отпускания, отказ короткой/тихой записи, server VAD только
  для followup, Stop/pagehide/offline/track-ended cleanup. Звук идёт напрямую по WebRTC;
  обычный turn не вызывает старые STT, CLI, Speech Formatter или отдельный TTS.
  Текст админки передаётся как input_text; text-only output поддерживается конфигурацией.
- Воспроизведение: generation done отделено от output buffer drained и клиентского
  фактического ненулевого audio signal. Только совместные подтверждения допускают followup
  и сохранение полного услышанного ответа. После прерывания полный непрослушанный хвост
  не записывается как услышанный. Точная граница услышанного в Safari пока не принята.
- `realtime_budget.py`: отдельные local owner policies для Realtime и expert jobs,
  ограничение attempts/sessions/responses/time/output tokens/наблюдаемого usage,
  дедупликация usage по response ID. Ошибки не возвращают лимит автоматически.
  Это не гарантированный абсолютный dollar cap: usage приходит после обработки.
- Visual Composer подключён к финальному input transcript и ранним output transcript
  fragments через существующий SpeculativePhoto/ImageCache; локальные схемы и widgets
  остаются прежними. Иллюстрация не блокирует голос, старый turn не меняет новую сцену.
  Отвергнутый answer_map не используется как обязательная заглушка.
- Подключены существующие typed clocks/timers/settings/weather/memory-denial tools.
  Таймеры имеют устойчивый device scope и не зависят от provider session; гостевой scope
  не открывает личную историю. Семантическая достоверность нативной речи до проверки
  обязательного текущего источника ещё не доказана серверным gate: default не допускается.
- `expert_jobs.py`: proposal/expiry/context revision, реальное пользовательское согласие,
  один активный эксперт, отдельный бюджет, pending function call с единственным output
  для настоящего call_id. Старый результат не перебивает новый turn; отказ не запускает
  CLI. Native эксперт требует PIN-подтверждённого взрослого и отдельного лимита.
  Реальные экспертные пробы этой миграции не проводились.

### 15.2. Модель, параметры, расходы

`gpt-realtime-2.1-mini` подтверждена официальной модельной страницей и отдельным бесплатным
GET metadata с текущим серверным ключом: HTTP 200, точный model ID совпал.
Это не успешное создание Realtime call и не проверка акустики.
SDK openai в окружении отсутствует; используются имеющиеся httpx 0.28.1/websockets 16.0.
Транспорт — Realtime API, не GPT-Live. См. `realtime-api-compatibility.json`.
Долговременный ключ остаётся в DPAPI; клиент получает только app session ID и SDP answer.

Целевой голос marin; сохранённый выбор пользователя и явно выбранный семейный голос
применяются при создании сессии. После первого audio output voice не меняется через
session.update. Записанные сто вступлений в native-turn не проигрываются.

Проверка штатным Codex model/list (0 модельных запросов) подтвердила:
ASTRA_HIGH = gpt-6-astra + high, SOL_XHIGH = gpt-6.1-sol + xhigh.
ARGON_DEEP использует уже разрешённый gemini-4-argon-medium, effort medium в model ID.
Каталог/валидаторы и Bridge передают фактический профиль без молчаливой подмены effort.
Повторный Codex offline audit: tools=[], 1 mock HTTP request, real_model_requests=0,
проверка изоляции пройдена. Это не проверка качества экспертных выводов.
ACP остаётся OFF, и больше не блокирует бытовой native путь.

Для расчётной оценки Mini используются официальные token rates на 10.11.2026:
text input/output $0.60/$2.40 за миллион, cached text $0.06;
audio input/output $10/$20, cached audio $0.30. Это не реальный счёт;
асинхронная input transcription учитывается отдельно. Новые paid Realtime/CLI/ImageGen
пробы не выполнялись. Владелец отдельно разрешил одну новую iPhone-пробу:
1 сессия Mini до 90 s, до 4 response attempts по 384 output tokens, асинхронная
входная gpt-transcribe; без CLI/ImageGen/автоповторов. Подготовка допуска — §16.2.
Ранее разрешённый телефонный ledger завершён: 3 STT attempts / 11.3945625 s,
2 Flash reservations, 800 TTS characters reserved. Reservation не означает фактическое
озвучивание 800 символов; физическая приёмка по этому счётчику не заявляется.

### 15.3. Family Identity и SpeakerIdentity через WebRTC

Существующие Family/PIN/epoch, SQLite Memory/ContextManager, SpeechBrain ECAPA в
.venv-speaker переиспользованы. Новых пользователей или альтернативной family DB нет.
`family_access.py` отделяет principal, client device, предполагаемого speaker,
подтверждённый профиль, conversation и native/provider sessions.

`realtime-speaker.js` + `realtime_speaker.py` копируют активное микрофонное аудио в
локальный PCM16 16 kHz mirror. До 6 секунд / 192000 bytes на segment и до 1 секунды
кольцевого RAM-буфера. PTT и server-VAD followup имеют server-generated segment nonce,
однократную отправку и проверку актуальной сессии. Это не второй STT. Embeddings
не отправляются OpenAI. Нет фоновых API-вызовов из SpeakerIdentity; raw PCM не пишется
на диск и освобождается после обработки. Тёплый worker освобождает предыдущие audio
references и входной tensor, сохраняя веса модели.

До согласий/образцов/калибровки показан unknown, а не «Узнал вас». На фактическом ПК
при аудите: модель установлена, family profiles=0, enrolled profiles=0, calibration=false.
Поэтому обработчик подключён, но семейная идентификация пока не готова к узнаванию.
Для регистрации используются прежние добровольные образцы и held-out calibration.

Локальная реальная проверка worker на уже разрешённом синтетическом marin-клипе
3.1 s дала embedding 192 components. Первое отдельное наблюдение холодного загрузчика —
12169 ms. Повторный свежий процесс с уже прогретым файловым кэшем — 2845.02 ms;
следующая обработка в том же worker — 69.73 ms. По одному наблюдению на условие,
не p95, не benchmark реальной семьи и не скорость Realtime ответа.
`realtime-speaker-local-check.json` содержит только обезличенные размеры/времена.

Native candidate преднамеренно не загружает личный архив даже при PIN cookie.
Сейчас native память — guest RAM-only; настройка remember=false не ослабляется,
а remember=true пока не включает долговременную native историю. Это видно в UI.
Смена распознанного говорящего либо несоответствие manual UX профилю закрывает старую
provider session. Старый результат распознавания не меняет новый turn. Автоматическое
распознавание/смена голоса без паузы ещё не приняты на реальных людях.

### 15.4. Характеры и голоса семьи

`family_assistant_preferences` — связанная таблица по существующему family_profiles.id,
миграция 7, ON DELETE CASCADE, schema version и atomic revision/CAS. При существующих
профилях перед новой миграцией выполняется SQLite backup. Prompt/preferences хранятся
в игнорируемой приватной БД, не в публичных JSON или GitHub.

В прежней семейной карточке добавлены ты/вы, имя/обращение, частота имени, язык,
семь character presets, длина, глубина, сложность языка, поле до 1500 символов,
выбор встроенного голоса, reset, проверка выбранного UX и готовый cached preview.
Свой prompt можно читать/менять только с собственным действующим PIN/epoch.
Чужой профиль не изменяется, stale revision отклоняется.
Удаление биометрии сохраняет характер; удаление человека удаляет оба вида данных.
Custom voice creation/клонирование не реализованы. Нет автоматического платного preview;
marin может использовать уже готовый клип, отсутствие cedar-клипа честно показывается.

Native manual PIN UX применяет голос и structured style при старте, проверяет effective
instructions. Произвольный prompt/имя/обращение передаются как отдельные низкоприоритетные
user data, не вставляются в системный слой. Это не открывает private-memory ACL.
Обновление prefs закрывает старую native сессию; новая конфигурация — на следующем Start.
Безопасное полноценное сохранение личной темы через rotation ещё не реализовано.
Изменение детских prefs закрыто до настройки настоящего серверного parental edit grant;
флажок биометрического согласия не выдаётся за такое разрешение.

### 15.5. Русский Speech Formatter и проверки

Legacy SpeechFormatter и audio.py канонически совпадают с a71b71e; код чтения цифр
не заменён. В native system instructions есть компактный Russian Pronunciation &
Number Grammar. `realtime_russian.py` использует прежний детерминированный нормализатор
только для точных tool data: display_text, spoken_text/spoken_date, explicit identifier
semantics и часы/минуты. Native audio не проходит postprocessing и повторный TTS.

`tests/data/realtime-russian-evaluation.json`: 100 независимо составленных примеров,
10 категорий; 90 normalizer/data cases и 10 акустических stress cases. Текстовые
проверки не доказывают ударения или произношение в реальном звуке. Нового синтеза нет.

Бесплатные проверки: native protocol/SDP/ownership/cancel/cleanup/usage, guest/PIN ACL,
семейные prefs/CAS/delete/reset, expert proposal/refusal/one-call/stale result,
существующий worker boundary и production browser client с fake media/network.
Полный набор и развёртывание — после финальной проверки ниже. Live native/iPhone/ESP32
этими fixtures не заменяются.

### 15.6. Ограничения допуска

Новый ограниченный live Realtime test budget разрешён владельцем; результат пробы
ещё не получен. Нет измеренного нативного cold setup/TTFA, подтверждённых acoustic
чисел/ударений или фактического iPhone. Не завершён строгий
mandatory-current-fact audio gate. Не включён private native retrieval, не принят
speaker-driven voice rotation/handoff, parental editing и physical speaker accuracy.
Основной engine остаётся legacy до отдельной приёмки; скрытого fallback нет.

Голосовые typed настройки из прежнего WIP теперь интегрированы: валидированные
voice/device preferences, readback, подтверждение найденного weather location и
Open-Meteo current card с TTL/rate caps. Точная исходная геопозиция владельца в
этом проходе автоматически не менялась; сервис не обещает автономное подключение
датчиков. Бесплатные weather tests используют MockTransport.

## 16. До деплоя сохранена рабочая версия; Демо 2 A/B

До перезапуска сохранён локальный ignored backup `data/backups/legacy-before-realtime-20261110T220200Z`:
архив source a71b71e, bundle опубликованной истории master@b09f2f3, онлайн backups
обеих SQLite (integrity_check=ok), проектные настройки и DPAPI-конфигурация,
100 готовых marin-клипов и их metadata (200 файлов, 11485006 bytes).
CLI credentials/home не копировались. Приватный архив не отправляется GitHub.
Указатель находится в `run/legacy-preservation-pointer.json`; source/backup hashes
и отсутствие провайдерских вызовов — `legacy-preservation-check.json`.

Нормализованные LF исходники `speech_formatter.py` и `audio.py` совпадают с a71b71e;
CRLF рабочей копии audio.py не считается изменением алгоритма. Старое произношение
и клипы доступны для сравнения. Записи последних домашних разговоров ради диагностики
не создавались; отдельного сохранённого файла каждого прошлого TTS-ответа нет.

`/demo2` — общий вход. `/demo2/a` и `/demo2/a/device` используют 25 hash-verified
legacy static assets a71b71e и старый голосовой путь. `/demo2/b` и
`/demo2/b/device` выбирают native-кандидат без автоматического запуска оплаченной
сессии. Это два клиента **одного обновляемого Brain**, не два независимых frozen
сервера. Полный старый source/config/data snapshot хранится отдельно для настоящего
отката, а не выдаётся за два одновременно неизменяемых backend deployment.

Быстрый откат — выбрать legacy/A, без изменения Git и удаления данных. Полное
восстановление старых баз из backup не выполняется автоматически: сначала сохранить
новые изменения и отдельно согласовать восстановление, чтобы не потерять свежую историю.


### 16.1. Бесплатная проверка перед развёртыванием

Полный regression suite: **1111 passed, 26.21 s**. Все 7 изменённых production JS
файлов прошли node --check. Demo A/B проверяет immutable asset hashes и запрет
подменённого baseline; native client tests выполняют настоящий production JS с
fake WebRTC/media/network, без API/микрофона. Это не проверка Safari или реального
WebRTC media с OpenAI. После последней настройки сохранённого голоса отдельно
повторяются native/browser fixtures до публикации.


### 16.2. Допуск новой iPhone-пробы B

Владелец дал новое отдельное согласие: 1 сессия `gpt-realtime-2.1-mini` до 90 секунд,
не более 4 серверных response attempts, максимум 384 output tokens на ответ,
асинхронная входная `gpt-transcribe`. CLI, ImageGen, отдельные legacy STT/TTS и
автоматические повторы исключены. Ориентир до $1 с запасом не объявляется абсолютным
денежным пределом. Старые бюджеты не переиспользуются, отказ setup не возвращает attempt.

`allowed_client_id` привязывает допуск к сохранённому клиенту iPhone. Проверка происходит
до создания provider call. Для сессии принудительно отключаются генерация изображений
и экспертные инструменты, даже если прежние настройки устройства разрешали их.
Настройки самого устройства при этом не перезаписываются. Приватная policy хранится
только в ignored `run/realtime/policy.json`; открытие страницы само не расходует попытку.

Исправлен найденный в реальном desktop browser дефект: на круглом экране отсутствует
footer, и native controls не добавлялись в DOM. Теперь они находятся внутри существующей
панели диагностики. Production JS DOM test воспроизводит именно эту разметку без footer.
B выбирает Realtime, а без API consent микрофон остаётся закрытым. Проверены desktop
viewport 390×844, A/B navigation и фактический raster 240×240. Это не физический iPhone.
Предварительное развёртывание af35bfe: `realtime-deployment-check.json` (бюджет тогда OFF).

Добавлены обезличенные persistent отчёты: стадии setup и каждого turn, response attempts,
доступный provider usage и оценка без входной транскрипции. Время измеряется на сервере
от начала сессии; input_ended — получение PTT release либо provider speech_stopped,
client_playback — получение сообщения о ненулевом сигнале браузерного audio analyser.
Их разность — диагностический proxy, а не доказательство времени первого полезного
слова или акустической корректности на iPhone. Запросы/ответы/PCM/биометрия в отчёт
не попадают; специальный тест проверяет allowlist. Полный regression: 1116 passed,
29.50 s; после дополнительной проверки привязки клиента native subset — 28 passed.

Текстовый native timer tool теперь допускает эквивалентные «5 минут»/«пять минут»,
сверяя валидированную длительность, и использует устойчивый scope устройства.
«Нет, спасибо» отклоняет pending expert proposal без запуска/нового ответа; без
предложения закрывает разговор. Full expert result доступен в раскрываемой карточке,
actual model/effort сохранены. Реальных экспертных вызовов в этом проходе не было.

Физический прогон выполняет владелец: открыть B/device, включить GoBot, дождаться
готовности и задать короткий вопрос
с датами; затем один содержательный followup и «Нет, спасибо». Готовые legacy клипы
не синтезируются заново. До получения звука/телеметрии native приемка не объявляется.


### 16.3. Фактически загруженный B и разрешённая проба

Код `384c5522d34440e067d6b689fd34e2cc69208dc1` опубликован в origin/master и
загружен службами. Перед перезапуском active_turns=0, active_voice_streams=0,
active_native_sessions=0 и pending_hangups=0. HTTPS, Brain/Bridge и A/B маршруты
проверены после запуска, HTTP200. Приватный HTTPS и существующая сеть сохранены.

В 22:31 UTC 10.11.2026 создана новая одноразовая owner policy. Начать единственную
сессию можно до 00:31 UTC 11.11 (21:31 10.11 по America/Sao_Paulo); сессия всё равно
ограничена 90 s и остатком срока policy. Consent Realtime и локальный SpeakerIdentity
включены в существующем профиле телефона по явным указаниям владельца. Другие профили
не менялись. Native сессия сама не запускалась, developer provider calls=0;
при выдаче допуска sessions_reserved=0. Подтверждение: `realtime-phone-trial-admission.json`.

Настроенный default voice marin; ранее явно выбранный голос может примениться при
создании. Фактический голос подтверждается session.updated/ready. SpeakerIdentity
подключён и модель установлена, но enrolled profiles=0/calibration=false: пока он
не может узнавать членов семьи. Образцы и калибровка требуют добровольного участия,
синтетическое тестовое аудио за реальный семейный отпечаток не выдаётся.

Приёмка на физическом iPhone, фактические audio latency/произношение и native visual
показ остаются ожидаемыми. Допуск не означает включение Realtime по умолчанию или
постоянный бюджет использования. Ошибка setup не запускает автоматическую вторую
сессию. Для сравнения остаются A и полный локальный backup до обновления.


## 17. Первый реальный iPhone-прогон B: обрыв речи и завершение

Источник — сообщение/скриншот владельца и content-free ledger, а не desktop-подмена.
`realtime-phone-first-trial.json`: одна разрешённая сессия, 3 response attempts,
setup acknowledged 2214.12 ms; input end → client audio signal 1259.08 ms для первого
и 1518.91 ms для третьего ответа. Второй ответ не имеет client playback acknowledgement.
Это не время первого полезного слова и не акустическая проверка произношения.
Владелец сообщил об обрывах речи, затем отключении после паузы.

Первые два output_tokens — **384/384**, равны тестовому потолку; во втором из 384
output tokens 345 обозначены provider reasoning_tokens (подмножество text tokens),
audio_tokens=27. Ограничение было слишком низким для этой проверки и объясняет риск
обрыва. Исходный response.done status_details не сохранялся, поэтому достижение
потолка не выдаётся за сохранённый статус max_output_tokens. Повышение лимита требует
нового согласия; прежняя policy не расширена и reservations не сброшены.

От старта до сохранения cleanup report 58642.87 ms, не 90 секунд. Hangup подтверждён,
active sessions=0. Точная причина закрытия не сохранена старым runtime; нельзя честно
объявить её timeout, Safari error или provider error. Расчёт response usage $0.01188468
не включает отдельно оплачиваемую входную транскрипцию и не является итоговым счётом.

Исправлены воспроизводимые дефекты обработки:
- Native close синхронно закрывает mic/меняет DeviceApp state; повторный close возвращает
  тот же promise. Старый draw-loop/legacy error handler не затирают причину и не рисуют
  error при нормальном end/timeout. Нажатие на выключенное лицо сохраняет последнее объяснение.
- Safe enum причины закрытия, длительность lifecycle, allowlisted provider error codes
  и completion counters сохраняются без transcript/PCM/raw error messages. Повторный cleanup
  не меняет первую причину. Совпавший код ошибки без ссылки на наш cancel event не игнорируется.
- Только correlated response_cancel_not_active после нашего response.cancel — warning,
  а неизвестная ошибка остаётся fail-closed. API semantics: официальный Realtime client-events
  reference допускает cancel без активного response, возвращая error без уничтожения сессии.
- max_output_tokens incomplete больше не становится тупиком followup: после реального
  окончания имеющегося аудио продолжение разрешено, а память помечается incomplete.
  Reasoning-only результат без аудио не считается услышанным и не запускает retry/followup.
- Исчерпанная одноразовая проба отклоняется клиентом до запроса микрофона/нового call.
  Нет автоматического второго оплачиваемого запуска, старый лимит остаётся исчерпанным.

Бесплатные проверки: full regression 1119 passed / 30.53 s, затем добавлены два
incomplete cases, целевой набор 83 passed / 6.72 s. Desktop browser: ручной Stop
без активной оплаченной сессии оставляет нормальную muted-сцену, mic closed; это не
повторение iPhone audio bug. Исправленный живой iPhone-прогон ещё не выполнен.
Новый визуальный OWNER DIRECT Wikimedia-first принят в текущую работу; scope не заменён.


## 18. Wikimedia-first и controlled Image API fallback

Новое owner правило реализовано внутри прежних `VisualService.images/_images`,
`attachment`, `VisualResponseComposer`, ImageCache и SceneManager; отдельного pipeline
нет. `ScreenPreferences.visual_source_policy` сохраняется в прежнем профиле устройства:
`wikimedia_generate` по умолчанию, `wikimedia_only` и `wikimedia_first` с опциональной
Openverse. Cached qualified asset проверяется до нового поиска. PageImages/Commons
проверяются до secondary/generation; сначала RU исходная смысловая группа, потом
целые нормализованные aliases. Изображения не задерживают native голос.

Критерии: явная article/entity связь либо caption match; допустимая лицензия;
отказ placeholder/logo, если не запрошены; безопасный HTTP/MIME/PIL decode;
long side >=240 и short side >=96. Это metadata-based gate, не VLM-проверка пикселей.
Уровень exact/overview и source/license сохраняются. Dictionary failure не исключает
поиск неизвестной составной темы. Ранее проверенные локальные diagrams/widgets остаются
доступны и не называются нейросетевой генерацией.

Генерация: прежний официальный `OpenAIImageGenerationAdapter`, gpt-image-2.6-flare,
1024×1024, JPEG, low quality/complexity; модель/параметры сверены с официальным Image API
reference. Это не реальная оплаченная проверка доступа/качества. Существующий Codex
image-only isolation blocker сохранён; согласие на Codex не переносится на API.
Default provider новых prefs — openai, но generation OFF/consent=false/limit=0.
Сохранённый старый provider не переписывается. Для фактических предметов предпочтение
illustrations больше не обходит retrieval. Творческий дракон/планета могут использовать
прямую разрешённую генерацию. Медицинский anatomy synthesis без валидации запрещён,
включая followup с медицинским subject и нейтральным текущим вопросом.

`generation_attempts` атомарно резервирует дневной лимит до вызова; `generation_lineage`
в том же приватном cache SQLite хранит модель, public visual subject prompt, style,
consent snapshot, outcome, usage, asset ID. Failed/cancelled attempt не возвращается;
неизвестный outcome того же cache key не запускается повторно автоматически в этот день.
Успешный asset повторно используется без синтеза; browser rendition сохраняет 1024,
device rendition 240×240. Доступный API usage сохраняется, итоговая денежная стоимость
пока null. При ошибке API ответ продолжается. Чувствительные запросы в этот путь закрыты.

В существующих «Устройство → Экран и внешний вид → Генерация изображений» появился
source policy select; прежние Auto visual, лимит и consent сохранены. Browser rich card
и круглый renderer помечают AI-generated. В нативной тестовой policy ImageGen по-прежнему
запрещён, новый бюджет на изображения не выдавался. Выбор источника сам ничего не генерирует.

Новые fixture cases (`test_visual_source_policy.py`): Wikimedia success/cache для
Moon/Oxheart/Falcon 9; empty/irrelevant/logo/tiny/corrupt → разрешённый mock generator;
policy/budget denial; optional secondary after Wiki; illustration preference без bypass;
cancellation/unknown outcome без повторной оплаты; medical followup gate. Прежние tests
подтверждают concurrent voice/visual, stale turn rejection и единый 240×240 contract.
Full suite до последней локальной доработки ledger: **1136 passed / 34.03 s**;
после consent snapshot/provider failure handling целевые ImageGen/policy: 18 passed.

Бесплатные реальные проверки `visual-wikimedia-first-check.json`:
- Чёрная дыра: Wikimedia Commons / M87, CC BY 4.0, 1179.19 ms, готовый decoded JPEG 240×240.
- Эндокринная система: Commons Endocrine English.svg через raster thumbnail,
  CC BY-SA 4.0, 929.89 ms, decoded device JPEG. Это не акустическая/медицинская экспертиза.
- Повтор чёрной дыры: cache_hit=true, 22.51 ms, source request counter не изменился.
Платных генераций/LLM для этих проверок 0. Фактический показ этих новых сцен во время
голоса на физическом iPhone и hardware ESP32 не подтверждён.


Дополнительно проверены provider outage без падения голоса/автоповтора и творческий
дракон. Дневной счётчик привязан к устойчивому server-injected client_id, а не
realtime-guest RAM scope: новая native сессия не обнуляет лимит и переиспользует
тот же разрешённый cached asset. API отображения usage использует такой же scope.
Это отдельный бюджет изображений, не разрешение на личную память.
После failure/creative cases full suite: 1138 passed / 32.61 s; затем stable-budget
регрессия и browser checks: 67 passed / 2.70 s. Перед развёртыванием выполняется
финальный полный набор.

Финальный полный набор после всех изменений: **1139 passed / 31.88 s**. Production JS syntax checks пройдены. Реальных оплаченных Image API/новых Realtime вызовов в этом исправлении не выполнялось.


### 18.1. Развёртывание исправлений

Код 9b78a1c (включая native исправления 3e9dc0b) опубликован и загружен после проверки
отсутствия активных legacy/native операций. A/B, profile/status API: HTTP200.
`realtime-visual-fix-deployment.json` фиксирует runtime, 1139 tests, исходную одну
израсходованную сессию и отсутствие её автоматического расширения. Владелец уточнил:
сначала речь прерывалась, после паузы беседа не возобновлялась. Новый ретест с потолком
1024 вместо 384 предложен, но до нового согласия не включается.

В настоящем desktop browser проверены выбранная policy Wikimedia → Generate-if-missing,
режим generation OFF/consent=false/daily limit 0, остальные варианты политики и загрузка
элементов настроек. Дополнительно поправлен старый текст UI: в native followup аудио
идёт OpenAI для server VAD, в legacy VAD локальный; молчание в native окне не объявляется
гарантированно бесплатным. Эта проверка не заменяет iPhone audio/network acceptance.
Legacy A, Speech Formatter, private backup и 100 marin-клипов сохранены.


## 19. Владелец разрешил постоянное ручное тестирование B

Новый OWNER DIRECT отменяет прежнюю одноразовую пробу для собственного iPhone.
Реализована явная owner_interactive policy: max_sessions/max_responses_per_session,
max_session_seconds, observed_token_limit и expires_at могут быть null. Это настоящий
uncapped режим, не подстановка большого скрытого числа. Null допускается только для
owner_interactive с конкретным allowed_client_id; developer_trial сохраняет scoped
ограничения. Старые usage/cancellation/call ledgers и отчёты не очищаются.

На ответ выбран поддерживаемый предел 4096 вместо слишком малого тестового 384.
API/провайдерские ресурсные ограничения остаются; это не обещание бесконечной длины
одного ответа или непрерывного фонового микрофона. Native expiry watcher учитывает
отзыв policy; Stop/idle/followup timeout/pagehide/offline по-прежнему закрывают звук
и микрофон. Следующий ручной запуск не требует нового разового разрешения.

Счётчики usage сохраняются без application spending cap; согласие не переносится на
CLI/ImageGen или автоматические платные developer прогоны. Default engine вне B пока
legacy; A и backup остаются для сравнения.

Browser preflight правильно понимает sessions_remaining/max_sessions=null вместо
ошибочного JS сравнения с нулём. В диагностике виден статус ручного тестирования.
Закрытые сессии вытесняются из RAM, а durable cancellation не позволяет переиспользовать
их IDs. Command deduplication вынесена в прежний SQLite ledger: лимит 512 команд больше
не закрывает долгую ручную беседу; повтор старой команды после вытеснения RAM-кэша
по-прежнему не выполняется.

Бесплатные проверки: более 100 session reservations и более 50 responses без old caps;
old timestamps без искусственного 90 s cutoff; другой client/нет consent запрещены;
повтор session ID/command ID запрещён; revocation закрывает активную fixture session;
свыше 256 command IDs сохраняют dedup; очищенный RAM cache не открывает replay/чужой
close. Native/browser/expert subset: 45 passed / 8.73 s. Full suite перед deployment
выполняется отдельно. Реальные вызовы разработчиком для этого переключения не запускались.

Итог полного набора: **1143 passed / 35.01 s**. GET native status теперь no-store, чтобы телефон не сохранял старое состояние «проба использована». Нового оплаченного developer вызова не было.


### 19.1. Допуск включён и проверен на сервере

Runtime 4f23908 опубликован и загружен; перед restart все legacy/native операции
отсутствовали. Новая owner_interactive authorization действует до отзыва: counts,
application session duration и expiry=null, output cap=4096. Привязка к прежнему
клиенту iPhone сохранена, realtime_consent=true. Старый policy snapshot сохранён
в ignored run/realtime/policy-history; usage SQLite не сбрасывалась. CLI/ImageGen OFF.

Реальный GET status подтверждает unlimited_manual_testing=true, sessions_remaining=null,
no-store; A/B/device routes HTTP200, active sessions=0 и pending hangups=0 на момент
включения. Новый developer оплаченный вызов не создавался. Подтверждение:
`realtime-owner-manual-admission.json`. Фактический iPhone audio retest выполняет
владелец в удобном ему количестве; старое отрицательное состояние страницы надо
обновить, чтобы загрузить исправленный browser preflight.


## 20. Случайное касание и «паук»/«плод» в native B

Аудит кода подтвердил два параллельных пути: native audio → Realtime ответ и committed
input audio → gpt-transcribe → текст для UI/визуала/context. Второй не подменяет аудио
основной модели текстом. Это не два последовательных STT и не legacy CLI/TTS.
[Официальный reference](https://developers.openai.com/api/reference/resources/realtime/server-events)
указывает на асинхронность и возможное отличие transcript от понимания native model.
Скриншот «Пауки» — request-side scene label, не доказательство правильного голосового
понимания и не готовая фотография. Исходное аудио и закрытые transcripts не сохранялись,
поэтому точный acoustic/ASR механизм прежней подмены не восстанавливается.

Последний доступный перед изменением content-free report: completed=1,
provider_errors={}, close_reason=page_hidden, input end→client audio signal 2065.23 ms,
setup ack 1754.95 ms. Это последний ledger, не доказанная идентификация конкретного
содержания вопроса со скриншота. Не объявляется новой акустической оценкой произношения.

### 20.1. Управление касанием

`DeviceApp.press/beginPress/cancelTapGuard`: при playing/feedback короткое касание
не вызывает NativeVoice.pttStart, Stop, endRecording или microphone capture.
Удержание 500 ms разрешает прежний путь намеренного прерывания. Pointer release/cancel
и native close отменяют таймер. Idle PTT начинается как раньше, без задержки.
В toggle mode нужен явный Stop, чтобы случайным касанием не оборвать речь.
Это предотвращение случайной отмены, не кэш/replay уже отменённого provider-аудио.
Фикстуры исполняют production device.js: short tap, cancelled pointer, stale timer,
deliberate hold, toggle. Реальное ощущение порога на iPhone ещё не принято.

### 20.2. Согласованность и подтверждённое уточнение

В NativeSession retrieval loading scene теперь avatar, а не query-only «Пауки».
SpeculativePhoto/ImageCache/Wikimedia-first сохранены; готовое фото по-прежнему требует
подтверждения сущности текстом ответа. Голос не ждёт картинку.

`response_alignment.py`: локальное сравнение повторённой превосходной конструкции и
существительного. «Самый ядовитый паук»/«самым ядовитым плодом» даёт suspected_mismatch;
синонимы/свободные перефразировки/неподходящая грамматика остаются unknown. Это не
универсальный semantic checker; возможны пропуски и ложные предупреждения (например,
близкие head nouns). Он не переписывает голос, не закрывает сессию и не вызывает LLM.
Нестабильное последнее слово delta отбрасывается; порядок input/output events независим.
При warning снимается неподтверждённая картинка, выбранное лицо продолжает речь.
В ledger остаются только alignment_counts без raw question/answer/entity.

Вне круга видна «Авторасшифровка» и кнопка «Ответить по этой расшифровке». Только её
нажатие явно отправляет текущий подтверждённый текст через имеющийся NativeVoice.sendText
в ту же сессию и голос; нет нового STT/CLI/отдельного TTS. Для распознанных quick tools
кнопка скрыта, чтобы не предлагать повторное действие. Кнопка защищена от двойного
нажатия, review привязан к turn_id, очищается при close/profile/новой реплике.
Это RAM/UI текущего вопроса, а не новые содержательные диагностические логи.

Native instructions дополнены просьбой уточнять неясный главный объект, а не заменять
его созвучным. Prompt не выдаётся за гарантированную точность распознавания.
Нативный быстрый audio path остаётся; автоматического ожидания внешнего STT до каждой
первой фразы не добавлено. Бюджет owner manual остаётся uncapped; CLI/ImageGen отдельны.

### 20.3. Проверки

12 grammar fixtures; native ASR-before-output и ASR-after-output conflict fixtures;
partial unfinished noun не даёт warning; initial retrieval сцены остаются avatar;
нет автоматического дополнительного response.create, warning счётчик без raw content;
production DOM correction требует click, игнорирует старый turn и не дублирует отправку.
**Полный набор: 1158 passed / 36.81 s**; production JS syntax checks пройдены.
Новых оплаченных developer вызовов нет; физический iPhone retest после deployment
остаётся отдельной проверкой владельца, а не подтверждённым результатом fixtures.


### 20.4. Развёртывание

Runtime 528c866 опубликован и загружен после проверки active turns/voice/native=0.
A/B и status HTTP200; pending hangups=0. Owner manual policy остаётся uncapped,
CLI/ImageGen OFF; существующие consent, память, кэш и legacy A сохранены.
Подтверждение: `realtime-touch-alignment-deployment.json`. После последней защиты
от возврата старой gallery отдельно прошли 42 device/composer tests. Чтобы телефон
загрузил новую защиту жеста и review controls, обновить страницу B. Это не новая
запись звука и не выполненный акустический ретест iPhone.


## 21. Круглый cover и двухэтапный визуал — OWNER DIRECT

Фактическая база этого прохода: master 84762ac (runtime 528c866). До изменений
рабочее дерево чистое; reset/stash/rebase не применялись. Прежняя A и локальный
backup сохранены. Развёртывание новой версии фиксируется ниже после idle guard.

### 21.1. Что изменилось

`device-renderer.js`: фото получает preview JPEG из того же кэша, сохраняет пропорции
и заполняет круг 240×240 через center cover. Исчезли двойные поля padded device.jpg
и внутреннего квадрата 200×200. Есть совместимость с прежними padded-only frames.
Схемы/SVG источники получают image_fit=contain; текст остаётся в safe area.
Compact gobot.ui несёт fit/stage/revision; это подсказка будущему renderer, а не
подтверждение реализации cover в LVGL или нового cropped аппаратного JPEG.

`visual_prefetch.py:TwoStageVisual` — turn-local coordinator вокруг существующего
VisualService.attachment, не новая поисковая система. Legacy SpeculativePhoto сохранён.
`VisualStages` хранит question_topic/provisional_visual/answer_topic/refined_visual/
topic_alignment_status. NativeSession планирует оба этапа фоновыми задачами; обычный
аудиоответ не ждёт картинки и не получает дополнительного CLI/STT/TTS/LLM-вызова.

Stage 1: final input transcription (или текстовый вопрос) → тема/короткая локальная
сцена → найденное изображение. Предварительный topic label снова разрешён решением
владельца §45; прежний always-avatar §43 этим заменён. Асинхронная транскрипция всё
ещё не доказывает понимание native audio. Если input transcript приходит позже
начала речи, Stage 1 раньше него обещать нельзя.

Stage 2: завершённое предложение либо >=8 устойчивых слов, без оборванного слова;
именная группа/явная связанная научная номенклатура/названный объект/процесс.
Примеры в проверках: Пауки→Phoneutria, кратер Луны→кратер Тихо,
сердце человека→Кровообращение человека (contain для схемы). Не всякая сущность
может быть надёжно извлечена такими правилами: unresolved/unknown сохраняет первый
визуал вместо неподтверждённой подмены. Это не ChatGPT-equivalent semantic model.

Не больше двух уточнений, дедупликация темы/ассета, старый Stage 1 не перекрывает
Stage 2. Рендереры держат прежнюю декодированную сцену того же turn до готовности
новой; fade 180 ms / reduced motion. Browser заменяет карточку в одном scene slot,
а не накапливает стадии каруселью. Для clock/timer quick intents optional image
lookup не запускается: фактический widget принадлежит серверному инструменту.

Mismatch: существующий conservative grammatical frame + обязательная связь новой
сущности с affirmative question-topic clause. «Паук/плод» предупреждает; unrelated
слова и предложения будущих тем не становятся final visual. Unknown не равен match.
При warning UI переходит к нейтральному лицу; автоматического платного исправления
нет. Гарантий распознавания любой смысловой ошибки это не даёт.

### 21.2. Источники, расходы, память

В native two-stage: кэш → Wikimedia article/PageImages/Commons → разрешённый
Generate-if-missing. Старый saved wikimedia_first нормализуется к этой политике;
Openverse legacy code/cache не удалён. Админка предлагает Wikimedia only либо
Wikimedia+generation и три visual strategy; default question_then_refine.
Настройки сохраняются существующим DeviceStore; никакой новой Family DB.

Stage 1 никогда не тратит деньги на неподтверждённую гипотезу. Возможность платного
fallback откладывается до устойчивого alignment, не более одного допуска за turn,
при отсутствии подходящего фото/существенной конкретизации. VisualService сохраняет
атомарный дневной счётчик, lineage/unknown-outcome guard, medical restriction и
actual-provider consent. Native owner policy всё ещё ImageGen OFF. Codex ImageGen
не объявлен изолированно доступным; новых разрешений на него этот проход не даёт.
Confirmed visual subject остаётся в существующей scoped памяти, provisional не
выдаётся за подтверждённый предмет. Новых raw household diagnostic записей нет.

### 21.3. Проверки и границы

Полный бесплатный набор: **1176 passed / 36.31 s**. Новые проверки: production Canvas
cover/contain и 240×240; source identity/stale load; browser scene replacement после
decode; 16 shared two-stage cases и native protocol flow до response.done;
wrong-turn presented signal игнорируется. Сохранены существующие >30 разнообразных
визуальных сценариев, memory/ACL/profile и legacy regression tests.

Реальные бесплатные Wikimedia/cache пробы: `two-stage-wikimedia-check.json`.
Пауки: provisional из кэша за 28.09 ms, Phoneutria — 1814.87 ms от старта
контролируемой пробы, CC BY-SA 4.0, preview декодирован. Кратер Тихо —
2051.33 ms, LRO Public domain, preview декодирован; медленный прежний кандидат
не перезаписал уточнение. Это не время native голоса и не тест iPhone: ответ
подставлен фикстурой, сети/кэш условия различаются. LLM/ImageGen/STT/TTS вызовов 0.

В in-app браузере production renderers с этими сохранёнными изображениями:
Stage 1→Stage 2, одна текущая карточка, late Stage 1 отвергнут обоими renderer;
круг заполнен без искажения пропорций. Отдельно показан фактический растр 240×240
на прежнем снимке муравьёв. Снимки локально: run/device-cover-preview.jpg и
run/two-stage-visual-preview.jpg (не публикуются как household telemetry).
Это сценарный стенд рендереров, не реальный Realtime voice run.

Content-free native ledger теперь разрешает visual_*_sent/candidate_ready/presented
тайминги. Presented приходит после декодирования/рисования видимой страницы,
проверяется current turn + фактически отправленный frame ID. Это клиентский сигнал,
не доказательство акустического/физического отображения на iPhone.
Новые реальные голосовые задержки не измерены; отсутствие ухудшения latency на
физическом iPhone ещё не принято. Платная генерация, iPhone и ESP32 не тестировались.


## 22. Silence close и выбранный владельцем характер

### 22.1. Расследование и исправление

В восьми последних content-free reports найдены command_failed без provider_errors;
самый последний report закрыт page_hidden. Содержание бесед и effective VAD payload
не записывались, поэтому конкретный пользовательский случай нельзя достоверно
приписать единственной причине по этим данным.

Найден воспроизводимый дефект: update_input ждал точного равенства словарей VAD.
Официальный Realtime session.updated возвращает полную effective конфигурацию,
включая дополнительные default поля. Добавление такого поля в production protocol
fixture воспроизводит прежний timeout подтверждения followup. Теперь
input_settings_applied сравнивает requested controls и допускает extra defaults;
опасные create_response/interrupt_response/idle_timeout изменения не принимаются.
В followup явно idle_timeout_ms=null: provider не должен создавать idle prompt.
Документация: [Realtime client events](https://developers.openai.com/api/reference/resources/realtime/client-events),
[VAD](https://developers.openai.com/api/docs/guides/realtime-vad).

Дополнительно устранена классификационная гонка: remote WebRTC close/EOF может
дойти раньше штатного terminal SSE. NativeVoice.transportEnded немедленно глушит
микрофон и звук, затем однократно читает owner-scoped /sessions/{id}/status.
Подтверждённый followup/idle timeout становится нормальным muted, а реальная/неизвестная
потеря связи остаётся error. Нет автоматического Start/reconnect/платного retry.
Сам status — только closed/reason, с прежним device/client/epoch контролем и no-store.

Followup requested/acknowledged добавлены в allowlisted timing ledger. Для будущего
command_failed сохраняются только action + ограниченный тип исключения, без raw
message/аргументов/содержания речи. Старые reports не переписаны.

Проверки: effective extra-default ack; отказ при auto-response/interrupt/idle prompt
и отсутствии turn_detection; тишина→followup_timeout без нового response.create;
terminal status чужому scope 404; production JS WebRTC-before-SSE normal close и
реальная потеря связи; mic выключен немедленно и нет нового session start.
Это mocks/Node, а не новый физический iPhone-прогон. Реальный повтор владельцем
после deployment остаётся необходимым.

### 22.2. Характер

На момент настройки Family profiles=0. Новый семейный профиль/PIN не создаётся и
личность не подтверждается автоматически. Явное пожелание владельца применяется
только к его уже разрешённому client-bound owner_interactive B: индивидуальные
предпочтения лежат в private run/realtime/policy.json. Их полный текст не публикуется.
Переиспользованы AssistantPreferences и preference_instructions/preference_user_data;
система Family/биометрии не дублируется. Если будет выбран подтверждённый Family
профиль, его preferences имеют приоритет над phone-owner style.

Structured манера проходит в разрешённый стиль, произвольные пожелания — отдельным
user item низшего приоритета, с acknowledgement. Это один setup item на сессию,
без дополнительного ответа/модели. Голос, guest/RAM memory, child/ACL/tool restrictions,
экспертные согласия и ImageGen OFF сохраняются. Стиль не означает узнавание говорящего;
другой человек на том же телефоне может услышать выбранную манеру, но не получает
личные данные. Индивидуальный семейный выбор требует существующего profile flow.

Тест с synthetic private preference подтверждает отсутствие его в system instructions
и public budget/status, role=user для пожелания, неизменный голос, отсутствие права
private memory/expert и отсутствие платного ответа при setup. Прослушивание характера
на реальном Realtime/iPhone ещё не оценивалось.

Итоговый бесплатный regression прогон объединённого пакета: **1180 passed / 37.45 s**.
Новых paid developer calls и синтезов вступлений нет.


### 22.3. Опубликовано и запущено

Runtime **2c276a614ce806715d9402b9ab2fd612bb55c067** отправлен в origin/master и
перезагружен после idle guard: turns/voice/native/pending hangups=0. A/B/panel/status
и обновлённые JS HTTP200; отдаваемый device renderer совпадает с опубликованным файлом.
Private owner style применён атомарно, прежний policy сохранён в private history.
Неограниченный ручной owner budget сохранён; voice=marin, expert/ImageGen OFF.
Family profiles не создавались, PIN/ACL/биометрия не изменялись. Публичный status
не содержит персональный промпт. Evidence: `two-stage-silence-deployment.json`.

Перед push весь prospective Git index и вся история проверены gitleaks: 0 findings.
Полный набор 1180 passed / 37.45 s; после дополнительного исключения Family-профилей
из phone-owner style отдельно 50 native/family-preferences tests passed / 14.16 s.
Обновить B в Safari, затем новый Start. Рекомендуемая ручная приёмка: короткий вопрос
→ ответ → молчание в followup → нейтральное завершение без Error и микрофон OFF;
потом новый ручной Start и оценка выбранного характера. Это инструкция владельцу,
не утверждение, что данный физический прогон уже выполнен.


## 23. Срочное исправление запуска с owner style

После включения характера реальные owner попытки закрывались setup_failed / user_stop
с provider_errors.other=1 до settings_acknowledged; службы и HTTPS оставались healthy.
Сырые provider ошибки ранее не сохранялись, поэтому их точный payload не восстановлен.
Найден дефект bootstrap preferences: client item ID pref_ + uuid.hex имел 37 символов;
заменён на 32-символьный uuid.hex. Provider input item IDs ограничены 32 символами
([официальная схема](https://developers.openai.com/api/reference/resources/realtime/client-events)).
Production socket fixture теперь проверяет это ограничение, чего прежний mock не делал.
50 native/family-preferences checks passed; новой платной developer пробы нет.
Характер не удаляется, voice и budgets не меняются. Подтверждение нового запуска
настоящим владельцем ожидается после загрузки исправления. Настройка погоды продолжается.


## 24. Незавершённая настройка погоды — сохранённый рабочий checkpoint

После startup hotfix 1d71913 начато исправление голосового подключения погоды:
SettingsTools получает шаги connect/location/confirm/verify, проверку перед записью,
отмену и current-turn guard; NativeSession — отдельную owner-bound capability
и чтение pending из правильного device context. Это пока локальный checkpoint,
не объявленная приёмка и не загруженная версия. Private device_settings_allowed
ещё не включён. Целевая проверка интеграции/визуала настройки остаётся незавершённой.
Впоследствии checkpoint опубликован вместе с экспертным проходом §25; это не приёмка настройки погоды.

Следующее явное указание владельца: вариант B принят для обычного разговора;
сейчас приоритет — завершить Realtime→Expert CLI Handoff. Эту незакоммиченную работу
сохраняем, не откатываем и не подменяем отдельной системой. Активных subagents нет.

## 25. Realtime → Expert CLI Handoff: бесплатная приёмка

Исходная база этого прохода: runtime `1d71913`, checkpoint `743287a` сохраняет
незавершённую настройку погоды из §24. Владелец сообщил, что B держит разговор и
его устраивает. Это пользовательская приёмка обычного разговора, не замер latency,
не акустическая проверка всех числительных и не реальный Expert CLI E2E.

Минимальный проход: проверить admission/catalog → закрыть consent race и лимиты →
сохранить готовые разборы с ACL → показать состояние в B → бесплатная регрессия →
отдельно согласовать одну реальную задачу. Bridge и Family не пересоздавались.

### Что добавлено и почему

* [ExpertJobs](../services/brain/gobot/expert_jobs.py): обработанный consent_ready
  устраняет гонку позднего ASR и expert_start; один confirmation turn используется
  один раз. Отказ/изменение задачи не является «да». Exact model/effort обязательны.
* [ExpertBudget / ExpertStore](../services/brain/gobot/expert_store.py): отдельный
  конечный grant client/profile/expiry/job-count, timeout, лимиты ContextPacket и
  результата. Согласие Realtime не разрешает CLI. После резервирования повторно
  проверяются закрытие, revision, права/Family epoch; гонка может консервативно
  израсходовать reservation, но не запускает CLI и не вызывает автоматический retry.
* Результаты — связанная таблица в существующей Brain SQLite (migration 8),
  profile_id/epoch/conversation. Только взрослый PIN-профиль + remember=true;
  remember=false остаётся в RAM. Чужой профиль, отозванный epoch и ребёнок не читают
  взрослый результат. Удаление Family профиля удаляет связанные карточки.
* expert_start возвращает один **accepted**, не вывод эксперта. По готовности
  отдельный user-level data notice возвращает результат в ту же Realtime-сессию;
  повторного function_call_output на исходный call_id нет. Central response lock
  сохраняется. Нативный голос не переключается, отдельный TTS/CLI на обычную реплику
  не добавлен. Реальное качество пересказа ещё не принято.
* Новый вопрос сохраняет готовый разбор на экране без автоматического перебивания.
  После закрытия доступен сохранённый результат собственного подтверждённого
  профиля; reconnect/restart не перезапускает CLI. Running после restart — interrupted.
  Окно followup закрывает микрофон, а не согласованный job до его собственного timeout.
* [Expert UI](../services/phone/dist/expert-ui.js) встроен в B browser/device:
  блокеры, точный model/effort, отдельный quota consent, статусы и полный безопасный
  textContent. Смена/закрытие профиля очищает карточки и инвалидирует поздний fetch.
  Новый параметр preferred expert передаётся только серверу handoff_version>=2,
  чтобы статический новый JS не ломал старый работающий backend при обновлении.

### Каталог и изоляция

| Профиль | Реальный model / effort | Что подтверждено |
| --- | --- | --- |
| SOL_HIGH | gpt-6.1-sol / high | Installed Codex model/list, без inference |
| SOL_XHIGH | gpt-6.1-sol / xhigh | То же; не молчаливая замена High |
| ASTRA_MEDIUM | gpt-6-astra / medium | Installed Codex model/list, без inference |
| ASTRA_HIGH | gpt-6-astra / high | То же |
| ARGON_DEEP | gemini-4-argon-medium / medium | Ранее сохранённый native Antigravity catalog |

[Санитизированные метаданные](expert-model-metadata.json). Каталог не доказывает
доступность inference по подписке. «Gemini 1» не определён и не подменён.
Офлайн-аудит Codex выполнен после изменения digest экспертных профилей:
1 synthetic mock HTTP request, tools=[], реальных model calls=0, isolated=true,
terminal AgentError от намеренного mock HTTP400. [Evidence](expert-handoff-isolation.json).
Это проверка ограниченного runtime, не замер полезного ответа и не ACP-допуск.

### Бесплатные проверки и оставшаяся реальная приёмка

Полная регрессия до финальных race-проверок: **1204 passed / 44.30 s**.
Финальная регрессия: **1208 passed / 46.69 s**. Browser QA фиксируется после развёртывания.
Новые tests/test_expert_handoff_acceptance.py используют настоящие Brain/Family/
Context/SQLite-компоненты, синтетические профили, provider socket и executor:
позднее согласие, один call/output/notice, точная модель, отказ/изменение области,
timeout/error/cancel/quota, новый вопрос/профиль, профильные ACL, ребёнок,
remember=false, restart без retry, пакет без чужой памяти, HTTP no-store, UI DOM.
Отдельные проверки гонки во время reserve_session не допускают старый CLI.

На проверенном live runtime: expert_jobs_allowed=false, отдельного policy.json
экспертов нет, Family profiles=0. Реальных экспертных тестов **0**; latency согласие→
эксперт→голос и расход CLI **не измерены**. Не менялись owner uncapped Realtime,
marin, ImageGen OFF, A backup, .venv-speaker и private HTTPS.

Следующий конкретный тест: один SOL_HIGH (gpt-6.1-sol/high), ContextPacket ≤3000
оценочных токенов, результат ≤6000 символов, timeout 90 s, одна попытка без retry.
Нужны отдельное согласие владельца и взрослый PIN-профиль в существующей «Семье»;
PIN не присылать в чат. Новый personal client отличается от гостевого телефона:
контролируемый test admission необходимо привязать к его фактическому client_id,
не открывая экспертов глобально и не обрывая текущую гостевую настройку B.
Телефонный прогон выполняет владелец: предложение → «да, Sol High» → одна задача →
тот же голос + полный результат. Отказ и смена темы/профиля проверяются отдельно.
Пока этот допуск не получен, эксперты остаются OFF; mock не называется iPhone E2E.

### Публикация и развёртывание

`78d6536fab95b1a7f839d0eace3600d3b9122e13` опубликован в master и запущен.
До обновления: active_turns=0, active_voice_streams=0, active_sessions=0,
pending_hangups=0. Обе SQLite сохранены штатным online backup, integrity_check=ok,
в ignored data/backups/before-expert-handoff-20261110T215914; исходный legacy
backup не изменён. Индекс и вся Git-история: gitleaks 0 findings; private runtime,
базы и домашние предпочтения не публиковались.

[Deployment evidence](expert-handoff-deployment.json): A/B, device B, expert-ui.js,
«Семья» HTTP200; handoff_version=2; model/effort metadata и matching isolation
подтверждены. Owner manual uncapped сохранён, expert_jobs_allowed=false,
ImageGen=false. Реальных model calls в этом проходе не было.
В настоящем браузере проверена раскрытая панель на device B: блокеры, пять
точных профилей/effort, checkbox отдельной квоты и ссылка на существующую «Семью».
Микрофон оставался выключен. Screenshot: local run/expert-handoff-preview.png.
Это desktop browser QA, не физический iPhone Expert E2E.

Финальное усиление ACL: неверный/отозванный PIN epoch скрывает не только сохранённые
результаты, но и список активных персональных заданий. После этой поправки **79
targeted native/expert tests passed / 20.04 s**; полная регрессия 1208 выше относится
к непосредственно предшествующей версии. Запрошен отдельный один SOL_HIGH E2E;
ожидание ответа не является разрешением, runtime admission остаётся OFF.
ACL-поправка `597d6991bb12ab9c9d0ae1d889e27c6b6a711d1a` также опубликована и
запущена после свежего idle guard (все четыре счётчика 0). A/B и status HTTP200,
owner manual unlimited сохранён, experts/ImageGen OFF; deployment evidence обновлён.

Откат: сохранённый A доступен по /demo2/a/device; отдельный native/legacy выбор
сохранён. Для экспертов достаточно оставить admission OFF; новые UI/таблица не
меняют обычный голосовой путь. Не удалять новую таблицу и не откатывать базу поверх
текущих данных. Полный возврат runtime требует отдельной проверки совместимости.

## 26. Visual fulfillment: от темы до файла или конкретной причины отказа

База: фактический HEAD `e69c880`, runtime `597d699`, master. Рабочее дерево перед
началом чистое. Сохранены Realtime B, Expert Handoff v2, незавершённая настройка
погоды, память/ACL, A и backup. Новых CLI/Realtime/STT/TTS/ImageGen проб **0**.

### Причины разрыва

* Noun extractor выбирал первое существительное: «скорость» вместо «орёл».
  Теперь снимается грамматический начальный вопросительный предложный оборот;
  предмет сохраняется до/после глагола. Explicit parser отделяет команду/«фото»
  от предмета, поддерживает show/find/generate/look-like.
* TwoStageVisual публиковал только frames с images. Miss/error отбрасывался,
  предварительный badge оставался без результата. Теперь miss — fallback
  Presentation с причиной, asset_delivered=false; topic label не success.
* Реальная проверка источника выявила дополнительные отказы: словарь «орел»
  содержит Aquila/Oryol/eagle, «луна» — Luna/moon. Раньше любое число значений >1
  блокировало EN-нормализацию. Теперь собственные имена не скрывают единственное
  нарицательное значение; несколько нарицательных смыслов остаются ambiguous.
  «Кратер Луны» не принимал статью «Лунный кратер»: добавлено регулярное RU
  сопоставление с сохранением главного noun и всех qualifiers. Нерегулярные связи
  не угадываются. Negative fetch policy повышена до 11, годный positive cache сохранён.
* Realtime не имела visual_request, а инструкция «web недоступен» не различала
  произвольный браузер и встроенный поиск. Теперь есть инструмент, alias из
  gobot_tool и capability/settings. Точная прежняя устная реплика не восстанавливалась
  из домашнего аудио: это аудит кода, не выдуманный raw provider forensic log.

### Реализация

[NativeSession](../services/brain/gobot/realtime.py) запускает explicit action по
финальному input transcript. Tool call присоединяется к одной turn-local задаче,
не создаёт отдельный visual stack. Аргументы не подменяют пользовательский предмет.
Поздний transcript ожидается только инструментом; обычный нативный голос не идёт
через дополнительный STT/CLI/TTS. Auto visual OFF / Minimal / answer-only не
блокируют явную просьбу; source/generation policy продолжают действовать.

[TwoStageVisual](../services/brain/gobot/visual_prefetch.py) публикует файл либо
recoverable fallback через прежний VisualService/ImageCache. Wikimedia-first;
explicit public subject после miss допускает уже разрешённую генерацию без ожидания
ответа модели. Неявная гипотеза ждёт alignment; mismatch/old turn/cancel блокируют
обновление. Реальный Stage 1 не заменяется неудачной Stage 2 карточкой.

visual_status показывает поиск, готовность и fallback. Browser/круглый renderer
показывают понятный текст; reason-коды скрыты из пользовательских facts.
Download/decode failure → scoped visual_failed → карточка без автоматического
retry/повторной оплаты. visual_presented проверяет текущий frame/turn; поздний ack
после ошибки игнорируется. Готовый файл не является подтверждённым показом на iPhone.

### Реальные настройки без их изменения

| Параметр | Сохранённое значение |
| --- | --- |
| native image_generation_allowed | false |
| profile generation_allowed | false |
| generation_consent | false |
| generation_mode | off |
| generation_daily_limit | 0 |
| generation_provider | codex |
| visual_source_policy | wikimedia_generate |
| automatic_illustrations | true |
| visual_strategy | отсутствует в старом JSON; validator default question_then_refine |

Генерация заблокирована серверной политикой и настройками; Wikimedia и локальные
карточки доступны. Codex ImageGen всё ещё не принят как isolated image-only
provider; оплачиваемый Image API не включался. Mode/consent/limit/provider и
unknown previous attempt имеют отдельные причины, не общее «картинки невозможны».

### Проверки и ограничения

* Полная итоговая регрессия: **1251 passed / 47.12 s**. Новые
  tests/test_visual_fulfillment.py и production Node checks. Промежуточный targeted
  native/visual/UI набор: 95 passed / 11.92 s.
* Fixtures: grammatical subject, explicit формы, late ASR, shared worker/tool,
  miss/error, policy/mode/consent/day-limit, permitted generation fallback без текста
  модели, current frame ack/failure, запрет подмены, explicit при auto-visual OFF,
  отменённые/старые turn. Generation/provider/audio здесь синтетические.
* Бесплатная настоящая Wikimedia: [evidence](visual-fulfillment-source-check.json).
  Орёл → article Eagle, CC BY-SA 4.0, реальный коллаж орлов; кратер Луны → article
  «Лунный кратер», LRO Tycho mosaic, Public domain, явно overview. Иллюстрация темы
  не подтверждает вид конкретного орла/место наблюдения или все факты ответа.
* Asset preparation без cache hit: орлы **1687.94 ms**, кратер **2599.90 ms**.
  JPEG 240×240 декодированы. Это два серверных наблюдения, не TTFA/iPhone/p95.
  Сопоставимого нового голосового before/after нет.
* Desktop browser QA: временный loopback fixture с production BrowserVisualRenderer
  и DeviceRenderer, public cached фото, без Realtime/API генерации. Изображения
  реально показаны в браузере и полном круге; fallback state проверен. Screenshots
  local run/visual-fulfillment-eagle.png, -crater.png, -fallback.png. Fixture остановлен.
  Это не native голосовой E2E и не физический телефон; устное отсутствие ложных
  обещаний остаётся отдельной приёмкой владельца, prompt не даёт такой гарантии.

Ручная проверка iPhone B: «С какой скоростью летает орёл?» → «Покажи орла» →
«Покажи кратер Луны». Ожидается фото; при source miss — конкретный generation
policy denial и карточка повторяемого запроса. Expert E2E из §25 всё ещё требует
отдельного допуска; в этом проходе он не выполнялся.

### Развёртывание этого прохода

Код `7b1d925f75bb5a5ba66001d3c1f94979948e7160` опубликован в master и запущен.
Перед остановкой: active_turns/active_voice_streams/active_sessions/pending_hangups
все 0. Online backup обеих SQLite: integrity_check=ok; ignored backup
data/backups/before-expert-handoff-20261110T223130 (имя унаследовано от helper).
Первоначальный A backup не менялся. Индекс и вся история проверены gitleaks,
0 findings. Приватные политики, предпочтения, базы и медиа в Git не добавлялись.

[Deployment evidence](visual-fulfillment-deployment.json): A/B и assets HTTP200;
оба device JPEG через штатный HTTPS реально декодируются в 240×240 (16 296 и
22 212 байт, ниже 65 536). Модель gpt-realtime-2.1-mini, marin; owner manual
unlimited, experts OFF, ImageGen OFF. Новых платных developer calls 0.
Физический iPhone/native audio ещё не проверен; обновить B перед ручным сценарием,
чтобы новая сессия получила visual_request и актуальные инструкции.

## 27. Включение image fallback по разрешению владельца 11 ноября

Владелец явно разрешил **до 20 изображений в сутки** через OpenAI Image API,
автоматически только после неудачи Wikimedia, 1024×1024 / low quality / low complexity,
без автоматических повторов и без платных developer trials. Это новое отдельное
разрешение, не повторное использование старых бюджетов. Разговор Realtime и CLI
эксперты сохраняют собственные допуски. Codex image-only provider не разблокируется.

Аудит снимка: ru.wikipedia.org достиг **нашего** дневного порога 80 HTTP requests;
Commons был на 74. Активного удалённого Retry-After не было. Это отказ локальной
квоты до полноценного поиска, не доказательство отсутствия фото на Wikimedia.
Один visual расходует несколько HTTP requests, поэтому 80 — не 80 разговорных картинок.

Добавлен private run/visual-source-budget.json: Wikimedia hosts делят общий предел
**60 HTTP/min и 2000 за rolling 24h**. Кэш и существующие счётчики не сбрасываются;
Openverse остаётся 8/min и 80/24h. Удалённые 429/Retry-After продолжают блокировать
источник независимо от локального допуска. Старый отрицательный cache по исчерпанной
квоте не блокирует новый допуск: только failure key учитывает revision лимитов,
положительные assets не удаляются. Пределы в available() теперь фактические.
[Правила источника](https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits)
требуют User-Agent, до трёх concurrent requests и соблюдения Retry-After; существующие
две slots/allowlists/MIME/decode/license checks сохранены.

Генерация: native policy image_generation_allowed=true и отдельный server daily cap=20;
на существующем связанном телефоне generation_allowed/consent=true, mode=missing,
provider=openai, daily_limit=20, source_policy=wikimedia_generate. Profile limit
не может превысить серверный. Ledger использует UTC-day и включает неудачные попытки;
смена разговора не обнуляет его. Чужие профили не включаются, client binding прежний.
Фактическая активация и runtime SHA фиксируются ниже после развёртывания.

Ключ существует; бесплатный GET metadata для gpt-image-2.6-flare вернул HTTP200.
Это не подтверждение успешной генерации. [Официальный Image API](https://developers.openai.com/api/docs/models/gpt-image-2.6-flare)
поддерживает модель; API оплачивается отдельно от Codex subscription. Фиксированы
size/quality/complexity/n=1; usage сохраняется. Лимит числа попыток — не обещание
абсолютного долларового потолка. Платных тестовых генераций в этом проходе **0**.

Дополнительно исправлен вопрос «Сколько у человека волос на голове?»:
предложная группа владельца «у человека» больше не становится предметом
«человек волос»; для счётного plural сохраняется «волосы». Проверены три порядка
слов. Реальная бесплатная Wikimedia вернула Public-domain иллюстрацию строения
волоса (Gray945.png), декодированную в 240×240, **1666.96 ms** без генерации.
Это схема, не фотография всей головы и не подтверждение числа волос в речи.

Оплаченная image worker не отменяется одним закрытием followup: микрофон закрывается,
пока ограниченный worker заканчивает работу. Stop, profile/pagehide/network cleanup
и жёсткий session timeout остаются в силе. Изображение не блокирует обычную речь.

Проверки: полный набор до последнего followup guard — **1263 passed / 62.89 s**;
итоговые targeted результаты и activation evidence фиксируются после завершения.
Модельная генерация/речь проверялись только fixtures. Физический iPhone и реальный
Image API output в этом проходе не подменяются metadata или unit tests.

Активация выполнена на runtime `eb4e4c8fe7611958a2b2cf8438196e68a35ed69c`,
опубликованном в master. Перед обновлением все четыре active/pending счётчика 0;
backup Brain/DeviceStore/ImageCache SQLite integrity_check=ok, ignored
data/backups/before-image-activation-20261111T054355. Native policy и настройки
сохранены локально, разрешение записано в private run/image-generation-authorization.json.

[Проверка включения](image-integration-enablement.json): real native status
image_generation_allowed=true, server cap=20; существующий owner phone profile
allowed/consent=true, mode=missing, provider=openai, daily=20. Client binding прежний,
manual Realtime unlimited сохранён, expert_jobs_allowed=false. Wiki budget=60/min,
2000/rolling-24h; ledger/backoff не сбрасывались. A/B HTTP200, hair JPEG HTTP200,
декодирован 240×240. Генераций разработчика **0**, фактический Image API output и
физический iPhone не проверены. Новая беседа/обновление B получает активную конфигурацию.

После финального followup guard: **87 targeted tests passed / 25.02 s**.
Промежуточный тест «нет, спасибо» обнаружил зависимость fixture от одного 10 ms
scheduling tick перед асинхронным SQLite close. Заменён ожиданием фактического
closed в ограниченном окне с обязательным cleanup; paid response по-прежнему запрещён.
Новый тест подтверждает, что followup закрывает микрофон, но сохраняет mock generation
worker. Проверка index/history gitleaks перед публикацией — 0 findings.

## 28. Разбор несостоявшейся передачи B → CLI и восстановление A

Владелец сообщил, что в последнем разговоре просил передать задачу в CLI, но не
получил результат. [Аудит существующего журнала](expert-handoff-blocker-audit.json):
последняя записанная сессия закрыта 11 ноября в **05:57:57 America/Sao_Paulo**,
причина user_stop, 4 пользовательских turn, 6 provider responses completed,
provider_errors пуст. Разница client_playback − input_ended: 1573.70, 1696.10,
1287.82, 1494.24 ms. Это сигнал клиента, **не первое полезное слово** и не акустика.

На момент проверки expert_jobs_allowed=false; отдельного expert policy нет;
семейных профилей 0; в expert ledger зарезервировано **0 запусков**, durable expert
results=0. expert_start при такой конфигурации не передавался модели. Запуск не
мог пройти предусмотренные серверные допуски. Это не подтверждённый timeout CLI.

Текст закрытой гостевой беседы не записывается в persistent native report; query,
answer и UI events очищаются при закрытии. Старый отчёт также не содержал этапов
expert tool. Поэтому **нельзя восстановить точную реплику модели или утверждать,
что именно в этой беседе вызван expert_propose**. Шесть responses при четырёх turn
не доказывают экспертный вызов. Домашние разговоры ради диагностики не сохранялись.

Подтверждённый дефект кода: общие инструкции предлагали expert_start независимо
от фактического допуска; expert_propose создавал awaiting_confirmation даже при
заведомой блокировке. Это могло создавать ложное ожидание передачи.

Исправлено в существующем pipeline:

* Компактный effective admission включается в session instructions; expert_start
  отсутствует при blocked admission, включая guest/нет согласия/нет лимита.
  Propose и согласие не считаются запуском; нужен настоящий accepted=true.
* Заблокированный expert_propose возвращает state=blocked, executed/accepted=false;
  не создаёт фиктивное задание «Ждёт согласия». В существующей панели сразу
  раскрывается «Задача в CLI не передана» с конкретными причинами.
* Финальный текст явной просьбы передать задачу независимо от model tool даёт
  UI-диагностику блокировки. Эвристика intent **не авторизует запуск**. Повторный
  final transcript того же turn не считает вторую просьбу.
* Persistent report дополнен allowlisted expert_activity/expert_blocked_reasons:
  requested/proposed/start_requested/accepted/completed и конкретные отказы.
  Нет текста задач, speaker/provider IDs или аудио. Исторические записи не дополняются
  выдуманными этапами. Счётчик blocked считает решения допуска, а не число заданий.
* ExpertJobs использует соседний ledger своего RealtimeManager; синтетический
  тестовый manager больше не обращается к production expert ledger по умолчанию.

Эксперты остаются **OFF**. Для реального запуска по-прежнему нужны отдельное
согласие на конечный лимит и подтверждённый взрослый Family/PIN профиль; инструкция
модели или разрешённая генерация картинок эти условия не заменяют. Реального
Realtime → CLI → spoken result на iPhone пока нет. Защита отмены, late consent,
одного запуска/одного function_call_output и private results сохранена.

A: frozen assets a71b71e сохраняют исходные SHA; поверх HTML подключён небольшой
compat layer. Локальные voice settings, CLI consent и conversation_id отделены
от B. В круглом A доступны прежние controls разрешений STT/TTS/CLI; readiness
проверяет только metadata, без provider generation. На существующем owner phone
сохранён private manual grant по просьбе восстановить A: bootstrap согласий один
раз, дальнейший локальный отказ сохраняется. Это не разрешение developer paid tests
или экспертам B. Микрофон не запускается открытием страницы, A/B используют общий
exclusive lock. Перед A нужно выключить B в другой вкладке. Полный прежний backup,
Speech Formatter, выбранный голос и 100 клипов не перезаписываются.

Бесплатная приёмка: **1269 passed / 50.57 s**; отдельно production DOM для A и
expert panel, bound readiness API, blocked proposal/no fake job, отсутствие приватного
текста в журнале, позднее согласие/отказ/отмена/профили/один executor — mocks.
Новых платных STT/LLM/TTS/expert/image проб **0**. Физический iPhone после этих
исправлений и понимание русского шёпота не проверены. Публикация/runtime SHA — ниже
после развёртывания. Backup Brain + DeviceStore SQLite integrity_check=ok:
ignored data/backups/before-expert-handoff-20261111T061141.

На отдельное предложение приёмки одного Sol High job владелец ответил:
**«Пока оставить экспертные запуски выключенными»**. Новый expert grant не создаётся;
реальная CLI-приёмка отложена по этому решению. Ручное сравнение A — отдельный
обычный legacy conversation path, не экспертная делегация из B.

## 29. Owner Full Test — реализация до активации

Новый OWNER DIRECT заменил прежнее решение expert OFF. Добавлены owner_testing.py,
защищённые gateway/Brain endpoints, SQLite reservation ledger и панель в существующем
интерфейсе. Подготовлены увеличиваемые через UI начальные limits: API estimate $10/day,
500 Realtime responses/day, 20 CLI jobs/day и прежние 20 Image API attempts/day.
Это оценка с резервом unknown usage, не абсолютный предел счёта; транскрипция отдельно,
CLI quota не API USD. Ручной owner и разовый developer расход учитываются отдельно.
Для нового developer acceptance подготовлены до 24 responses в двух Realtime sessions,
3 CLI tasks, 2 коротких STT и 1 image с expiry и без auto retry.
**Исторический этап до d49b574; активация описана в конце §30.**

Public expert task на bound owner device отделён от права читать личный архив.
Child/private ACL и task confirmation сохраняются. Без подтверждённого профиля result
RAM-only. Native private retrieval пока не реализован; offer remember=true не означает
долговременную память. Семейных профилей/калибровки в установке пока нет.

Mini/full: [оба API ID metadata200](realtime-model-metadata.json); strict config ACK,
model-specific pricing и новая session при смене. Только услышанный RAM context может
переходить при явном изменении настроек в тот же client/profile epoch. Поздний audio
continuation эксперта имеет отдельный playback lifecycle; непрослушанный хвост не
считается услышанным. Реальный voice/expert E2E ещё не выполнен.

Для B baseline сохранены прежние DSP/near_field/VAD .55. RMS .012 / 180 ms способны
целиком отменить тихий PTT: одинаковый synthetic RMS .003 отвергается baseline,
проходит opt-in quiet_ptt в production JS test. Это не доказательство качества шёпота.
Диагностические presets меняют по одному browser NS/EC/AGC, server NR/strength или
VAD параметру; track settings, config ACK, Transcribe и фактический answer различаются.
Raw audio не сохраняется. Автоматической смены B на full/quiet нет.

Полный free regression до continuation guard: **1275 passed / 50.98 s**;
после guard targeted **82 passed / 24.06 s**. aiortc 1.16.0 установлен только в project
.venv для будущей WebRTC приёмки; optional requirements-acceptance.txt, runtime deps
не обновлялись. Новый deployment и его evidence фиксируются после этапа.

## 30. Новая цель C — GPT-Live, сохранение A/B

Следующий OWNER DIRECT и уточнение: **A — legacy, B — текущий Realtime Mini,
C — GPT-Live в общем Brain**. Конечная Live-цель заменяет прежнюю Realtime-цель;
B не переключается на другой движок/настройки автоматически.

[API-проект](live-model-access.json) вернул gpt-live-1 и отдельный gpt-live-transcribe.
Публичная документация описывает gpt-live-1. Live 1.1 API **не подтверждён**; ID не
выдумывается, ChatGPT cookies/internal API не используются. Metadata — не voice session.
Live session ещё не запускалась; C не объявлен принятым/default.

Client delegation маршрутизируется в existing Quick Intents/Tool Executor, источники,
Visual Pipeline и только подтверждённый ExpertJobs/Bridge. Дополнительная платная
текстовая LLM не подключается скрытно. Если для обычного delegated вопроса нет
обработчика/источника, это функциональный пробел; обязательный долгий CLI недопустим.

Следующий этап: Live transport/session, timeline/delegation, full-duplex C в существующем
UI, duration billing/finalization, ограниченные реальные пробы. Работа §29 сохраняется.
Опубликованный HEAD 34976fb и запущенный eb4e4c8 не откатываются. A compatibility fix
также пока не deployed; после сообщения владельца «ничего не происходит» добавлены
явная стадия включения/ожидания Safari и пояснение Enable → удержать круг → вопрос.

Этап §29 уже развёрнут на `d49b574`, [activation evidence](owner-full-test-activation.json).
Перед restart все active/pending счётчики 0, WAL-aware backup Brain/DeviceStore
integrity_check=ok, ignored data/backups/before-expert-handoff-20261111T065910.
Owner mode ON на прежнем owner phone binding: Mini/baseline сохранены; CLI public
admission enabled, blockers=[], пять exact profiles metadata/isolation verified.
Image API остаётся ON/20; A/B и compat/owner UI HTTP200. Private memory не открыта.
Новых paid developer calls 0, C пока не создан. Общий default за пределами explicit
demo routes не переключён. Полный 1275 + поздние targeted 82 и 14; iPhone pending.

## 31. Реализация C до реального допуска провайдера

Добавлены [LiveManager](../services/brain/gobot/live.py), отдельные contract/provider/API,
Timeline, cumulative-duration ledger и [браузерный клиент C](../services/phone/dist/live.js).
Это тот же FastAPI/Brain: Quick Intents/SettingsTools, настоящие таймеры, общий
VisualResponseComposer, ExpertJobs/Bridge и существующий локальный ECAPA mirror.
Общий код визуала вынесен без второго стека в voice_visual.py; A baseline не менялся.
Маршруты C: `/demo2/c`, `/demo2/c/device`; B остаётся Mini/baseline, без auto migration.

Провайдер: `/v1/live/sessions`, attach той же session, delegation=client, store=false,
пустые allowlists browser data channel. Session.started проверяет model/voice/instructions/
store/delegation/allowlists; API key остаётся на сервере. Метаданные 1.1 не подтверждены.
Sideband listener установлен до Close; финальный cumulative usage не суммируется.
Один ограниченный повтор attach допускается только ради закрытия известного ID,
не ради повтора оплаченного вопроса. Неизвестный результат остаётся unconfirmed.

Input/output transcript разделены по acoustic timestamps/event_id. Delegation не содержит
готовой задачи; ограниченное ожидание контекста, typed validation, operation dedup и
существующие подтверждения предшествуют действию. Реальный delegation_id отделён
от operation_id/CLI session. CLI result → commentary, не Realtime function output.
Карточка результата публикуется до попытки речи и при новой теме не перебивает её.

В C микрофон непрерывный, EC включён, нет старого RMS/180ms admission gate и второго STT.
Stop локально глушит speech и блокирует старый хвост; Cancel task и End отдельны.
Тишина 45s без playback/jobs приводит к normal idle; таймеры не отменяются Stop speech.
Фактически проигранная PCM-активность клиента отличается от append ACK/транскрипта;
RMS-индикатор не является доказательством услышанного слова или полного конца мысли.

**Открытый продуктовый пробел:** документация Live разделяет voice frontend и reasoning
backend. Общий быстрый информационный backend у нас отсутствует. Клиентский маршрут
к инструментам/экспертам реализован, но обычную делегацию нельзя честно считать
полноценным ответом. Не подключена скрытая платная LLM и не запускается CLI на каждый
вопрос. Владельцу предложен gpt-6-luna как отдельное решение; до согласия выдаётся
конкретный статус, B остаётся рабочим разговорным вариантом.

Память C сейчас guest/RAM-only, remember=true не объявляется долговременной памятью.
PIN/preferences не открывают private archive неизвестному голосу. Смена профиля закрывает
provider session и очищает временный transcript/tasks; при неподтверждённом cleanup
переход профиля блокируется. Семейных профилей/калибровки в установке по-прежнему 0.

Бесплатный полный regression: **1286 passed / 52.94s**. Включены C protocol fixtures,
настоящий SQLite timer через mocked Live, реальный ExpertJobs с fake CLI, replay,
setup cancellation, cumulative 12→15s, RAM cleanup и production JS full-duplex/Stop/Close.
Это не paid voice/CLI acceptance и не iPhone. Реальный canary отделён в
`scripts/live_acceptance.py --real`: серверный developer limit, synthetic silence,
таймер, decode PCM, финальный Close; без домашнего аудио и автоматических retries.
Runtime/результат провайдера будут дописаны после deployment/canary.

C опубликован и запущен на `e86c29f` после idle-check и online SQLite backup
`data/backups/before-expert-handoff-20261111T081338` (Brain, DeviceStore и ledgers,
integrity=ok). Private owner policy сохранена и дополнена Live: 60 min/day,
600s/session, developer до 2 sessions / 180s. Image20, B Mini/baseline не менялись.

[Реальный canary таймера](live-acceptance.json): gpt-live-1/marin подтверждены
session.started, WebRTC connected, настоящие timer widget/expiration, 129 декодированных
ненулевых PCM frames, финальный Close подтверждён. Backend create+attach 1998.15ms
**без локального ICE/microphone setup**; первая PCM-активность относительно команды
1222.53ms. Это не первое полезное слово и не iPhone. Final15s = estimate$0.0125.

[Второй Live canary](live-expert-acceptance.json): synthetic offline TTS → WebRTC,
Live1/marin setup1508.34ms. Native transcript не сохранил команду «Спроси Сол»;
CLI0, handoff не принят. Это не тест живого шёпота и не доказательство превосходства
B/C. Final72s = estimate$0.06; оба Live sessions закрыты, unknown finalization0.
Developer Live2/2 использованы, автоматического повтора нет. Синтетический входной
Denis использован только тестом в RAM, не возвращён в продукт/ожидание/выходной голос.

[B text canary](realtime-expert-acceptance.json): Mini, одна proposal SOL_HIGH,
expert_start0/CLI0, предложение осталось awaiting_confirmation, idle close штатный.
Расход Realtime estimate$0.0122114, private/home transcripts не использовались.
Исправление: прямое поручение теперь привязывает consent к точному серверному снимку
ввода, вместо буквального совпадения model paraphrase. Модельная подмена scope
отбрасывается; quoted/narrated «спроси Sol» не даёт права. Tool выдаёт next_action
expert_start, когда задача уже подтверждена. Новые C status fragments не меняют
task revision до готового delegated intent; Stop помечает непрослушанный хвост.
Бесплатные целевые проверки после исправлений: 50 passed. Повторная ограниченная
приёмка B выполняется после deployment; C Live budget заново не открывается.

A: поверх неизменных baseline assets добавлен ограниченный Enable timeout. После
8s показывается ожидание Safari/микрофона, после18s поколение операции инвалидируется,
локальный клиент закрывается и допускает повторное включение. Зависшее ожидание
больше не остаётся без статуса; причина на физическом Safari ещё не подтверждена.

## 32. Принятое решение по Luna и итог текущих реальных canary

Владелец явно разрешил gpt-6-luna в C: 2048 input / 512 output, concurrency1,
без retries, общий estimate$10/day, developer до4 запросов. Добавлен отдельный
live_backend.py, fixed-origin Responses, exact `/responses/input_tokens` gate,
store=false/tools=[]/effort=none. Его задача — обычные ответы; инструменты остаются
в Brain, сложный анализ предлагается одному CLI-эксперту с подтверждением.
Context Manager передаёт только разрешённый packet; дельты не становятся отдельными
пользовательскими записями. Текущий вопрос не обрезается, лимит останавливает генерацию.
Backend ledger хранит хэши операций/counts/usage, не домашний текст.

Поток законченных предложений → Live commentary; output transcript Live по-прежнему
ведёт Stage2 визуала. Новая тема отменяет старый быстрый backend, а status-вопрос не
уничтожает экспертную задачу. Доступ к прошлому приватному архиву native пока отсутствует.
Бесплатные backend/protocol/owner/expert/A tests после интеграции: **34 passed**.
Полный regression до Luna: **1288 passed /53.40s**. Реальная Luna приёмка приведена ниже.

Исправленный [B → Sol High → B](realtime-expert-acceptance.json) на runtime927d3c5:
один CLI job, queued/running/completed, gpt-6.1-sol/high, число323 в настоящем результате,
полная карточка и 249 декодированных ненулевых PCM frames после результата.
Отправка команды → result12,225.86ms; Realtime estimate$0.01228888; hangup подтверждён.
Это typed input, не проверка голоса/слуха на iPhone. [До исправления](realtime-expert-acceptance-before.json)
proposal не дошла до expert_start. Astra/Argon сейчас только metadata/isolation, без новых real jobs.

[Image fallback](image-fallback-acceptance.json): реальный Wikimedia miss → production
VisualService → gpt-image-2.6-flare, 1024square/low, elapsed7245.85ms, три JPEG варианта
1024/480/240 декодированы. Input65/output824/total889, оценка около$0.025; не invoice.
Одна developer image attempt, повторов0, iPhone render ACK не проверен. Image20/day не повышен.
Live developer2/2 использованы, final87s, voice estimate$0.0725, unconfirmed0.
Всего до Luna: 2 Live sessions, 2 Realtime sessions/5 responses, 1 CLI job, 1 image,
новых STT/TTS0; резервы/usage не сбрасывались. Физические iPhone/ESP32 pending.

Luna ON в Owner Full Test после нового прямого разрешения. [Четыре реальные пробы](live-backend-acceptance.json)
завершились gpt-6-luna/effort none, store=false, tools none: input164/238/264/268,
output47/49/50/46, reasoning0, count endpoint совпал с actual input usage. Объяснение,
продолжение темы, числа/даты и сравнение пауков/насекомых дали непустой связный текст.
Суммарная estimate$0.0001894. Exact count занял548–1472ms; первый текст1233–2813ms,
полный результат1769–2943ms. Всего4 наблюдения, без p95 и без вывода о слышимом TTFA.
Генерация каждого ответа≤512, один shared SQLite lease; unknown/cancel сохраняет
резерв и блокирует пересечение нового запроса до ограниченного lease timeout30s.
Лимит developer Luna4/4 использован, Live2/2 не возобновлялся.

Связь Luna → Live commentary с тем же delegation_id проверена production-session
fixture; **совместный новый real Luna→Live voice прогон ещё не выполнен**. Реальные
Live voice/timer/Close и реальные Luna ответы проверены по отдельности. Owner phone
может тестировать C интерактивно в сохранённом общем допуске. Это не новая developer
квота и не основание заявлять качество тихой речи или произношение по транскрипту.

После интеграции: полный free **1293 passed /55.56s**, включая cross-instance backend
concurrency, Stop/очистку output source, нормальное idle, profile close, отсутствие
текста в диагностическом отчёте. Live закрытие теперь сохраняет только allowlisted
числовые стадии/счётчики и finalization reason, с указанием разных clock domains;
не сохраняет transcript/audio/домашние prompts. Исторические сессии не реконструируются.

Личная память C остаётся RAM-only, включая экспертные результаты: offer remember=true
не превращает непроверенный native speaker в авторизованную долговременную запись.
Смена настроек/голоса закрывает provider session; восстановление личного архива и
переходы с персональной памятью не объявлены готовыми. Speaker enrollment/calibration
и физическая iPhone/ESP32 приёмка по-прежнему отсутствуют. C не заменяет B/default молча.

Почему Luna API вместо CLI на каждом вопросе: Live — speech frontend с backend
делегацией, а долгий CLI сохранён отдельным экспертом. Решение по API Luna было явно
предложено и разрешено владельцем, с отдельным учётом. First-text Luna и готовность
CLI-задачи — разные метрики; 1.23–2.81s и12.23s не доказывают сравнительное ускорение
одного и того же голосового задания. Полный совместный C voice прогон остаётся за
телефонной приёмкой/новым developer допуском, старые2 Live и4 Luna не переиспользуются.

Закрытие C дополнительно проверено на race WebRTC EOF → поздний terminal event:
server-owned status определяет normal idle, mic немедленно закрыт, ошибочный экран
не появляется. Late setup ID финализируется даже после локального deadline;
unknown create без ID блокирует новый paid create, known reject освобождает reserve.
Эти edge cases проверены fixtures/production JS, не новым оплачиваемым прогоном.

Финальная бесплатная проверка этапа: полный1296/59.82s до последних UI/epoch guards;
после них81 целевой тест/8.69s. Экран C использует собственные playback/backend states,
не ожидает Realtime response.done и не подписывает Live как Realtime. Возврат к idle
не означает закрытие continuous mic; End/pagehide/profile revocation закрывают его.

Настройка предпочтительного эксперта C теперь проходит через strict LiveOffer и
общий ExpertJobs validator: выбранная Astra Medium не превращается в Sol High.
Настройка применяется при следующем включении, что указано в UI; явно названная
модель в поручении имеет приоритет. Выбор профиля сам не подтверждает задачу.
После этой правки68 целевых тестов прошли; дополнительно52 экспертных/Live checks.

Финальное [развёртывание](live-deployment.json): code9e6d0bb опубликован и запущен,
перед restart Brain/B/C active0, pending hangups0. Последний WAL-aware backup
`data/backups/before-expert-handoff-20261111T092611`, Brain/DeviceStore и5 ledgers,
integrity=ok. A baseline SHA/assets проверены; все A/B/C routes и scriptsHTTP200.
Сгенерированные browser/preview/device assets получены по HTTPS и декодированы.
Это не ACK физического дисплея. Политики/кэш/память/счётчики не сбрасывались.

Effective owner: C Live1/client ON, Luna ON; B Mini/baseline; API estimate$10/day,
Live60min/day/600s-session, Luna500 requests/day, CLI20 jobs/day, Image20/day.
Developer ledger: Live2, Luna4, Realtime5 responses, CLI1, Image1; API estimate$0.12243,
pending_usage0, Live unconfirmed0. CLI quota отдельно. Исторические speech/opening
бюджеты не использованы. Общий root default пока legacy; explicit B/C не подменяются.

Откат без удаления данных: завершить C и открыть `/demo2/b/device`; для прежнего
нормализатора/голоса — `/demo2/a/device`. C можно выключить в Owner Full Test.
Не запускать два микрофонных режима одновременно. Телефонная приёмка C: Enable один
раз → простой вопрос → продолжение → таймер → Stop → новый вопрос → «нет, спасибо»;
отдельно тишина45s, pagehide/return и тихая речь. Смотреть фактический voice/backend
и числовую telemetry; не сохранять домашнюю запись. Новых developer paid calls нет.

## 33. Доступ с iPhone — 11 ноября, после сообщения «A/B/C не открываются»

Проверка [сетевого доступа](phone-connectivity-check.json): Brain health и HTTPS
`/demo2`, A/B/C device routes отвечали200, сервер Tailscale Running. iPhone был
offline, один bounded Tailscale ping не получил ответа. На адресе без порта443
listener отсутствует; рабочий URL — `https://plan.tailffc57c.ts.net:18786/demo2`.
После включения Tailscale на iPhone владелец подтвердил открытие страницы в Safari.
Это подтверждение доступа к странице, не приёмка голосовых сценариев. Приложение,
лимиты, firewall и Serve/Funnel не менялись, сервисы не перезапускались, paid calls0.

## 34. Единый разговор C ↔ A — 11 ноября

Основание: владелец подтвердил ручную работоспособность всех A/B/C, предпочитает
C при включении и A для подробного диалога. Это пользовательская оценка, не
контролируемое сравнение распознавания/стоимости. Исходный HEAD `0b81d5c`, дерево
чистое; B и frozen A сохранены. Требование — spec §55.

Добавлено [серверное состояние режима](../services/brain/gobot/conversation_modes.py)
и [общий клиент](../services/phone/dist/unified.js) поверх прежних A/C. Root `/`
и `/device` открывают C (`gpt-live-1`, client delegation, прежний разрешённый Luna).
Сама загрузка страницы не открывает платную сессию. «Экспертный режим» и «давай
разберём подробно» закрывают Live, затем включают существующий A. Его AUTO не
подменялся: Antigravity Flash Low/Medium по прежнему router; Sol Medium пока
не зарегистрирован как отдельный профиль. Speech Formatter/кэш marin не менялись.
Возврат — «живой разговор»/«вернись к обычному разговору». End/«стоп»/тишина10s
сбрасывают выбор на C без нового paid create. Сравнительные `/demo2/a`, `/b`, `/c`
сохраняются; standalone B model/DSP unchanged.

Live idle сокращён с45 до10 секунд; учитываются свежие input/playback сигналы.
Stale flags, незавершённый visual и карточка экспертной задачи не держат платное
соединение открытым. Ожидание активного быстрого backend имеет отдельный предел30s.
Уже принятый выполняющийся ExpertJob сохраняет прежний deadline≤90s и не отменяется
просто по паузе; это ожидание работы, не followup-простой. До его завершения Live
остаётся оплачиваемым. Для долгого диалога в A Live закрыт на всё время CLI-ответов.
Server close/cleanup/final usage сохранены; без подтверждения A не допускается.
В A окно продолжения10s, server scope lifecycle и конечный backend timeout;
пустая followup-запись не вызывает STT. «Стоп» на основном экране означает End.

Контекст движков — существующая Memory RAM, с новым server-generated guest scope,
principal/client/profile-epoch binding, remember=false. Личный архив не загружается;
профиль/права/End инвалидируют mode lease. Погода/настройки и таймеры используют
прежнюю device identity, а не новый guest memory scope. Новая семейная БД не создана.

Бесплатные проверки: полный **1316 passed /52.67s**, затем **97 passed /8.09s**
после изоляции HTTP fixture; [18 сценариев](../tests/test_conversation_modes.py),
[production JS fixture](../tests/unified_browser.cjs). Проверены точные команды и
не-команды, C-close-before-A, RAM continuity, ACL/epoch, отсутствие persistent
conversation, настоящий local timer через voice endpoint, Stop, idle/reset без
нового create, production root и сохранение сравнительных страниц. Provider/CLI
заменены тестовыми реализациями; новых платных вызовов нет. Физический iPhone
C↔A, Safari autoplay после перехода, тихая речь и акустика ожидают владельца.

Во время нового HTTP fixture обнаружена запись синтетической Owner policy в рабочий
run. Она восстановлена из private backup092611; тест переведён в tmp_path. Повторная
проверка97 подтверждает неизменный hash рабочей policy. Usage ledgers не откатывались,
лимиты не обновлялись. Это исправленная ошибка тестовой изоляции, не смена допуска.

**Оставшийся блокер исходного сценария:** русский локальный wake word по-прежнему
не настроен/не принят. Установленный local Whisper — не проверенный keyword model;
автоматическое облачное распознавание standby не включалось. Сейчас Start кнопкой.
Нельзя считать фразу «ГоБот» рабочей активацией по результатам этих fixtures.
Новых разрешений на оплату разработческих проб не запрашивалось/не использовалось.

Опубликован и запущен code commit **`1de0cdfee3bb650ac348e1343d94df7a2035acc8`**.
Перед restart повторно Brain turns/voice, B/C и pending hangups=0. После запуска
[HTTP/runtime проверка](unified-conversation-check.json): root/device/unified.js и
все A/B/C device routes HTTP200, C default=live, idle10, Live unconfirmed0,
owner Live/Luna ON, API estimate$10/day, Live60min/day, Image20/day неизменны.
A frozen asset hashes совпадают с baseline. В desktop IAB реально открыт `/device`:
показаны «Живой разговор · C», кнопки обоих режимов и End, инструкция10s;
Start не нажимался, платная сессия/микрофон не запускались. Это UI-проверка,
не физическая телефонная приёмка и не голосовой E2E.
Private WAL-aware backup перед этим запуском:
`data/backups/before-unified-20261111T141521`, integrity=ok; перед копированием
Brain turns/voice, B/C и pending hangups=0. Финальный targeted97/8.38s прошёл.

## 35. Исправления после телефонных замечаний: нет картинки и переход A

База `master@257818b`, дерево чистое; работал code1de0cdf. Владелец сообщил:
основной экран показывал ошибку изображения, Live устно соглашалась перейти в A,
но перехода не было. Это **провал телефонного сценария**, несмотря на прежние fixtures.

В коде подтверждены три разрыва: старые C entry points не загружали unified.js;
parser отвергал суффикс A/А; native server command полагалась на delegation либо
последующий client activity path. По сохранённой телеметрии нельзя установить,
какой именно C URL использовался владельцем: раньше report не содержал этот флаг.
Новая numeric telemetry включает unified_mode и счётчик mode_switching без текста.

Исправлено: C URL теперь монтируют тот же координатор, parser принимает естественные
точные команды («давай перейдём…», «режим A/А»), bounded input-transcript control
срабатывает без delegation. Ожидаются audio-end/activity или фактический output,
а не одна сетевая пауза; поправки/новая реплика инвалидируют pending control.
Сервер сначала фиксирует switching, закрывает Live с final usage, затем клиент
действительно включает A. Устное согласие модели не считается подтверждением.

Визуал: Presentation metadata avatar_fallback сохраняет причины в диагностике;
основной canvas/DOM не выводят сообщения об отсутствии картинки, лимите генерации
или ошибке decode. До decode остаётся говорящее лицо, готовое изображение плавно
заменяет его. Поиск/Wikimedia-first/ImageGen limits не менялись. Готовый Stage1,
таймеры, погодные и содержательные карточки/схемы сохраняются. Frozen A bytes не менялись.

Новая приёмка: native transcript chunks → устное «давайте» → **без delegation и
heartbeat** → реальный manager.close с fake provider → A mode ready; отдельные
варианты A/А, незавершённый ввод/поправка, production live.js+unified.js bridge
с fake media/HTTP, speaking-face canvas, failed decode, сохранение Stage1 и таймеров.
Это бесплатные protocol/component/JS проверки, не новое реальное голосовое испытание.
Реальные iPhone переходы после исправления, Safari autoplay и ASR остаются для владельца.
Paid developer calls0; budgets/ACL/private memory не расширялись. Wake word по-прежнему
не настроен, Start кнопкой. Полный итог и deployed code фиксируются после прогона/idle guard.
Бесплатная проверка: **1327 passed /66.00s**, дополнительно целевые98/8.98s;
Owner policy hash после прогона не изменился. WAL-aware private backup:
`data/backups/before-unified-20261111T165836`, integrity=ok. Before-backup и свежий
idle guard: Brain turns/voice, B/C, pending hangups=0. Актуальный release — ниже.

**Опубликован и запущен code `7b4e7eeb2b50498634920b2dab0ecd90735eea11`.**
После fresh idle0 выполнен обычный restart loopback services + прежнего Tailscale HTTPS,
без изменения listener/firewall. [Runtime/HTTP evidence](unified-conversation-check.json):
root/device, старые C panel/device и JS HTTP200; все C страницы содержат unified.js
и data-unified=true. DefaultC/idle10, owner Live/Luna ON, unconfirmed Live0,
A asset hashes unchanged, Image20/day, Live60min/day и общий estimate$10/day сохранены.
Повторная desktop browser-проверка этого выпуска недоступна: CUA не предоставляет
ни одного браузера. Поэтому здесь HTTP + production JS/canvas fixtures, а не новая
реальная UI/акустическая приёмка. На iPhone обновить `/device` или старый C URL,
сказать «давай перейдём в экспертный режим A» и проверить фактическую метку A/микрофон.

## 36. Исполнение таймера и погоды в C без зависимости от delegation

Владелец сообщил, что Live советует самостоятельно поставить таймер/посмотреть
погоду на телефоне. Стартовая база master@d7ef26a, дерево чистое, runtime7b4e7ee.
По коду существующий executor работал только после session.delegation.created:
модель могла ответить отказом, не вызвав маршрут вообще. Наличие инструмента в
инструкции не обеспечивало его исполнения. Домашний разговор для диагностики
не записывался; точный provider event trace этой жалобы не сохранялся.

Сервер теперь использует existing Quick Intents и общий route/executor для
таймера/часов/погоды также по native input transcript, после input-end activity
или фактического ответа при отсутствии активного ввода. Сетевая пауза сама не
запускает действие. Поправки/новый turn/close отменяют ожидание. Проверки прав,
диапазонов и источника остаются прежними. Expert/LLM из этого пути не запускается.
Общий operation claim до await исключает повтор побочного эффекта при поздней
или конкурирующей delegation. Результат передаётся commentary(null/real ID),
виджетом и local_tool_status. Ошибка исполнения завершает статус без автоматического
повтора и без передачи исключения/секретов. Исходная речь не архивируется.

Исправлен отдельный context gap: pending duration таймера сохранялась в timer
namespace, а читалась из device settings namespace. Теперь учитываются обе
существующие очереди pending, без новой памяти/семейной базы. Продолжение
«на пять минут» и погодный мастер используют правильные серверные состояния.

Проверка реальной конфигурации телефона выявила weather.enabled=false.
По прежнему прямому поручению владельца восстановлена основная точка погоды.
Единственный кандидат Open-Meteo проверен, текущие данные
реально получены и валидированы до атомарного сохранения. Это бесплатные реальные
HTTP-запросы источнику, не модельный/голосовой E2E. Координаты/идентификаторы не
публикуются: [безопасный отчёт](weather-tool-source-check.json).
Перед изменением private WAL-aware backup `data/backups/before-unified-20261111T171516`,
integrity=ok, активных Brain turns/voice/B/C/pending hangups0.

Новая бесплатная приёмка: native transcript без delegation → настоящий SQLite
таймер + widget + commentary, поздняя/конкурирующая delegation без дубля, намеренный
повтор в новой реплике, уточнение duration, погодная карточка с проверенным source,
мастер permission→location→confirm→ready, другой device/profile, отмена, corrected
phrase, отсутствие input-end, неизвестный outcome без retry/утечки исключения.
HTTP погоды в fixtures подменён; Brain/Memory/LocalTools/SettingsTools настоящие.
Production live.js проверен с fake media/network, включая pending инструмента и
сохранение duplex input. Новые paid developer calls0; лимиты/согласия не расширялись.
Акустический ответ Live после этих исправлений на iPhone ещё не подтверждён.
Дополнительно поздняя delegation прежней реплики после нового вопроса не возвращает
UI/инструменты в старый turn: тихое уведомление привязано к настоящему delegation_id,
а текущая тема и её карточка сохраняются. Отдельный regression fixture это проверяет.
Полный бесплатный прогон итогового кода: **1337 passed /84.25s**; целевые проверки
перед ним60/26.29s. Hash Owner Full Test policy совпадает с private backup171516;
лимиты и usage ledgers не сбрасывались. Фактический запуск нового code commit
фиксируется ниже после публикации и свежего idle guard.

**Опубликован и запущен code `f9b1f1e61501c2f15ce2c204cf9b7f7896f405d7`.**
Перед restart все Brain turns/voice, B/C и pending hangups=0. После запуска
[runtime/HTTP проверка](unified-conversation-check.json) подтвердила bridge v2,
native clock/timer/weather routes, сохранённую погоду владельца, root/C coordinator
и A/B/C HTTP200. Frozen A hashes unchanged, defaultC/idle10, Live unconfirmed0;
Image20/day, Live60min/day и общий estimate$10/day прежние. Supervisor PID15584.
Новая paid Live-сессия ради проверки не создавалась. Для реальной iPhone-приёмки:
обновить `/device`, начать разговор, сказать «поставь таймер на десять секунд»,
проверить timer widget/срабатывание, затем «посмотри погоду» — источник Open-Meteo
и погодная карточка. Пошаговый мастер проверяется явной командой «настрой погоду»;
read-only запрос без настроенного дома после §41 уточняет город для разового ответа.
Это оставшаяся физическая/акустическая приёмка, а не уже выполненный тест.
Откат к предыдущему коду7b4e7ee возможен управляемым выпуском после idle guard;
согласия, usage ledgers и актуальные пользовательские настройки не откатываются.

## 37. Прогноз, погодная графика, естественные таймеры и 400 сценариев

Новая жалоба iPhone на runtimef9b1f1e: текущая погода отображается без weather icon;
завтрашняя недоступна; Live снова не завершила таймер. Предыдущие1337 fixtures не
доказали полный живой маршрут. По коду точно подтверждены: weather_unsupported на
любой будущий период, renderer выводил только число; парсер не принимал ряд
инфинитивов/вежливых форм; SceneManager очищал timer scene при новом turn. Точную
распознанную фразу жалобы восстановить нельзя: домашние транскрипты не сохранялись.

Добавлены WeatherClient.forecast, bounded daily fields и typed WeatherDisplay/Day.
Сегодня/завтра/выходные выбираются по IANA timezone места, max16 дней, TTL15мин;
source arrays/date continuity/числа/диапазоны проверяются. Другой город проходит
существующее подтверждение; новый запрос не меняет его молча. Временная пометка
weather_followup разрешает «а завтра?» только после погодного инструмента.
Источник для нынешнего места реально вернул16 дней, America/Sao_Paulo, 11–26 ноября:
[source evidence](weather-forecast-source-check.json), бесплатно, без координат/ID.
Установлен и закреплён только tzdata2026.6: Windows не имела IANA timezone database.

Weather.com проверен по [официальному Getting Started](https://developer-dev.weather.com/docs/getting-started):
нужен отдельный ключ/аккаунт API; доступа в проекте нет. Он не подключён и не выдаётся
за источник. Open-Meteo [официально поддерживает16 дней](https://open-meteo.com/en/docs).
Почасовой, исторический и месячный прогноз остаются явным пробелом этого выпуска.

В production Canvas добавлены векторные погодные значки, даты/осадки и листание
нескольких дней; DOM — полная таблица. ImageGen для weather graphics не вызывается.
SceneManager хранит активные device timers между turn, защищает full timer от
позднего speculative visual, рисует малый countdown поверх новой сцены. Local expiry
однократно подаёт сигнал через уже разблокированный AudioContext, без STT/TTS/CLI.
При закрытом/замороженном Safari звук не гарантирован. Profile/speaker scope change
очищает timer UI; явная отмена из Brain передаёт timer_state теми же IDs в DOM/Canvas.

Парсер принимает «можешь засечь таймер…», инфинитивы, полторы/четверть, составные
длительности и десятки с единицами; unsupported «сто пять» не сокращается до пяти.
Громкость фона в client RMS не считается надёжным speech-end: фактический ответ
с media timestamp после входа может завершить ожидание validated command. Output
также возобновляет проверку, если прежнее bounded ожидание закончилось; одна query
проверяется однократно до её исправления. Вызов модели не заменяет operation claim.

[400 авторских сценариев](../services/brain/assistant-skills.json) собраны по
[категориям Алисы](https://alice.yandex.ru/support/ru/station/skills/) и
[Alexa](https://digprjsurvey.amazon.com/csad/help/node/GGYT25QXMYBECH2E).
100 local paths (включая уточнения/честные неподдерживаемые периоды), 240 conditional
conversation/visual/expert paths, 60 not connected/restricted. Это не400 реализованных
API и не400 настоящих модельных испытаний. Добавлены детерминированные перевод единиц,
проценты, календарные операции, текстовые операции, монетка/кубик. Все идут через
прежние Quick Intents/LocalTools/Brain. Каталог сам не повышает ACL и не входит целиком
в каждый prompt. В Owner Full Test отображаются counts/readiness. Отсутствующие
умный дом/музыка/покупки/календарный аккаунт/приватные действия не получают false success.

Бесплатная приёмка включает250 формулировок таймера с реальными временными SQLite
записями, отрицания/цитаты/неоднозначность, forecast timezone/cache/malformed payload,
native weather followup, noisy activity, cancel IDs, production DOM/Canvas и400
записей inventory; проверяются160 local/blocker routes, а240 conditional записей
не считаются240 новыми модельными тестами. 747 первоначальных целевых проверок
после исправлений прошли; после удаления чисто декларативных проверок используется
более короткий функциональный набор. Общий прогон,
real voice canaries и запущенный commit фиксируются ниже по завершении.

Computer Use не смог надёжно определить URL Chrome и остановил Windows UI-действия;
обход не выполнялся. Реальная браузерная визуальная и физическая iPhone-проверка
нового вида пока не подтверждены; canvas/DOM fixtures не приравниваются к ним.
Владелец отдельно разрешил3 новые Live-сессии/180s суммарно,10 Luna,$2estimate,
без CLI/ImageGen/retries. Допуск добавляется к существующим счётчикам, не сбрасывая их.
Итоговый общий функциональный прогон: **1791 passed /108.53s**. Перед ним удалены240
чисто декларативных per-entry assertions из числа тестов; данные400 сохранились.
После последних добавлений future-date phrasing выполнены **339 passed /45.47s**
(weather/native tools/mode controls), ранее timer/legacy целевые360/44.25s.
`pip check` прошёл. Private WAL-aware backup перед выпуском:
`data/backups/before-unified-20261111T180602`, integrity=ok; active turns/B/C0.
До применения нового developer grant Owner policy совпадала с сохранённой рабочей;
owner daily caps и старые usage rows не изменялись этим кодом.

**Реальные оплачиваемые пробы — code97d64be, только synthetic input.**
Через настоящий WebRTC/Live gpt-live-1, marin, локальный Piper Denis исключительно
как источник тестовой русской фразы (не голос ответа и не домашний микрофон):

* [Таймер5s](live-tool-timer.json): native input «Можешь засечь таймер на5секунд»,
  SQLite timer/widget, server expiry, output transcript «Таймер на пять секунд
  запущен. Время вышло»,177 decoded audible frames. Prefix вызвал сначала
  clarification, затем выполнена одна команда; это не второй timer.
* [Прогноз завтра](live-tool-forecast.json): actual source-backed forecast card на1
  день; Live начала «По прогнозу на двенадцатое ноября…».188 decoded frames.
  Canary был закрыт до полного чтения всех чисел: это подтверждение начала озвучки
  и карточки, не доказательство точного акустического произношения всего прогноза.
* [Одна сессия: создать→остаток→отменить](live-tool-continuity.json): Live сказала
  «таймер запущен на одну минуту», «примерно пятьдесят одна секунда», «таймер отменён»;
  реальные timer_status и timer_state.cancelled_ids,383 decoded frames. Voice/session
  не переключались. Ни CLI, ни Luna для этих трёх инструментальных сценариев не было.

Во всех3 final_usage_confirmed=true. Backend create+attach1.236–1.970s;
input queued→first decoded audio3.113–3.555s **включает произнесение вопроса и
служебные фразы**, не равно end-of-speech→useful-word. Полезное слово и акустика
iPhone не измерены, p95 не заявлен. Playable PCM/transcript не означают проверку
слуха или Safari autoplay. Графика подтверждена production JS/canvas fixtures,
реальный просмотр Chrome заблокирован указанным выше UI guard.

[10 настоящих Luna-вызовов](skills-luna-acceptance.json) завершились, фактическая
модель gpt-6-luna, input157–255 токенов, output24–73, estimated$0.0004854.
Темы: сад, готовка, язык, наука, обучение, дом, письмо, игра, техника, планирование.
Это direct production text backend без Live voice; качество всех400 ответов и
factcheck источниками этими десятью примерами не подтверждены.
[Сверка ledger](weather-timer-real-usage.json):3Live/53provider seconds,10Luna,
total estimate$0.04465207, pending0, новыхCLI/Image0; old attempt/call IDs сохранены.
Тестовые timer rows ровно2: completed1 и cancelled1. Повторов платных canaries нет.

**Дополнительное ужесточение после наблюдения early delegation:** backend больше
не исполняет префикс составной timer duration только по delegation offset. Он ждёт
input-end/activity либо фактический output после input и берёт полную выросшую
реплику; timeout не запускает действие. Новый fixture: «пять минут» + early
delegation + «и тридцать секунд» → ровно1 timer330s. Финальные targeted328/45.19s
прошли. Это последнее изменение проверено бесплатно; реальные3canaries выше
выполнены до него, developer session/call quota не возобновлялась ради повторения.
Фактический финальный runtime фиксируется ниже после idle guard и публикации.
Погодный intent дополнительно исключает объяснения о снеге/солнечном ветре и
температуре тела/кипении: это не запрос текущей погоды. Финальный weather/tool набор
**307/23.98s** прошёл. Source-backed данные и scoped timer state не подменяют
общие научные/медицинские вопросы. Public canary report скрывает место настройки;
в Git не добавлены координаты, household audio, биометрия или личные preferences.
Перед финальным restart сохранён ещё один private WAL-aware backup с уже
учтёнными paid trials: `data/backups/before-unified-20261111T183143`, integrity=ok,
Brain/B/C/pending hangups0. Лимиты владельца Image20/day, Live60min/day, estimate$10/day
и baseline A сохраняются; developer allowance не продлевался.

**Финальный code `4931c49b76d6968a599249e3c197876e97adb003` опубликован и запущен.**
Supervisor20720. Fresh idle guard перед restart: Brain turns/voice, B/C, pending
hangups0. [Runtime/HTTP evidence](unified-conversation-check.json): bridge3,
native forecast/utility/readiness,400 scenarios, owner weather configured;
root/device/A/B/C/JS HTTP200, все C URL unified, defaultC/idle10, unconfirmedLive0,
frozen A hashes unchanged. Browser transport/Brain/Bridge listener и авторизация
не менялись. Paid evidence относится к97d64be; последний streamed timer guard
проверен отдельно бесплатно, финальную акустику не объявляем принятой.

Для проверки владельцем: обновить `/device`, «можешь засечь таймер на десять секунд»,
наблюдать отсчёт/срабатывание; «какая погода завтра», затем «а на неделю»; запустить
минутный timer, спросить остаток, отменить — круг должен прекратить отсчёт.
Настоящий iPhone/тихая речь/фоновое поведение Safari остаются отдельной приёмкой.
Откат интерфейсом — сохранённый A, без уничтожения текущих данных. Управляемый
code rollback этого последнего guard —97d64be после idle, сохраняя usage/settings;
более ранний source требует совместимой миграции новых developer-policy полей,
а не восстановления старых ledger/согласий из backup.


## 38. Внедрение графического комплекта владельца

База прохода `master@c017a07`, dirty tree был чист; работал code4931c49.
Новый источник — архив владельца SHA256
`da28b30238bc7509deadfea319cf0ce32d4b5437d60751db3c22c423adc222f7`.
[Манифест](../design/visual-language/import-manifest.json) фиксирует сохранённые
192screen SVG,72face SVG,109icon SVG,25board SVG,34layout,12scenarios, исходные
токены/guide и Figma importer. Вложенные генераторы/импортёр не исполнялись.
Наличие source SVG не объявляет готовыми музыку, умный дом, будильники или иные
отсутствующие backend adapters. Фактический реестр возможностей остаётся прежним.

**Реализовано в текущем продукте:**

* [Импорт данных](../scripts/import_visual_language.py) проверяет ZIP paths,
  лимит распаковки, XML и активное содержимое SVG; генерирует компактную
  библиотеку. [design-primitives.js](../services/phone/dist/design-primitives.js)
  рисует проверенные Path2D и DOM SVG, без eval/HTML от модели/внешнего SVG.
* [DeviceRenderer](../services/phone/dist/device-renderer.js) использует72
  каталожных варианта лица/3скина и109semantic icons;53 уникальные геометрии
  в исходном комплекте сохранены без выдуманного разнообразия. Выбор24 выражений
  ожидания добавлен в существующие настройки устройства, рядом с eyes/mouth,
  цветом и reduced motion. Это не Family profile и не новая база пользователей.
* Настоящие speaking/listening/thinking/offline/error состояния управляют
  выражением. Рот реагирует на actual playback RMS; микрофон имеет отдельную
  пиктограмму. Декоративные настройки не меняют права, голос или провайдера.
* Погода:51px значение,52px vector icon; завтра — диапазон/осадки, прогноз
  до16 дней —3 читаемые строки на странице. Браузерная таблица использует те же
  векторы. Значения только из существующего WeatherDisplay/Open-Meteo, не из
  макетов. Timer50px с реальным deadline, progress ring лишь при известной
  duration_ms; восстановленный deadline не получает выдуманную долю готовности.
* Истёкший таймер удерживается до «Таймер услышал»; новая реплика/idle не
  скрывает сигнал. Кнопка закрывает UI-сигнал, не останавливает иной звук/задачи.
  Scope/profile invalidation очищает таймеры как прежде. Нет фиктивных pause/+1.
* Локальный Noto Sans, OFL, Font Awesome attribution и18цветовых токенов.
  Critical safe box36..204; круглый photo cover, diagram contain, stale guards
  и фактический image-presented ACK сохранены. Error image не заменяет лицо.
* [Read-only atlas](https://plan.tailffc57c.ts.net:18786/visual-atlas.html) открывается
  из настроек экрана.192 макета, поиск/разделы, лица/скины и пиктограммы; никаких
  обращений к микрофону, платным API или настройкам серверных прав. Большой
  reference bundle грузится только при открытии атласа, не на каждом turn.

**Проверки и границы:** новое офлайн Skia-растерирование использует тот же
production JS, локальный шрифт и реальные Canvas/Path2D, не картинки из атласа.
Проверяются72варианта/109glyphs, поведение таймера при expiry/dismiss/new turn/
scope clear, reduced motion и отсутствие visual-error на круге. PNG проверены
визуально локально. Это сильнее fake canvas, но не Safari/iPhone или ESP32.
Сохранённые приватные настройки/биометрия/аудио/ledger в Git не добавляются.
Новых model/Live/CLI/Image API вызовов в этом проходе0, бюджеты не повышались.
Окончательный результат suite/публикация/backup фиксируются ниже после выпуска.

Дальнейшие привязки192 макетов требуют реальных инструментов: playback музыки,
Home Assistant, alarms/calendar/sensors остаются соответствующими readiness
разделами. Source Figma plugin сохранён; настоящий запуск/визуальная приёмка
в Figma не выполнены. Не заявляется, что все34 reference layouts уже имеют
производственные источники данных. A/B/C transports и Brain не переписаны.

Проверено перед выпуском: **1814 passed /111.57s**; после изменения только формата
checksum manifest —8/3.62s. DOM atlas fixture проверяет192screens, фильтрацию12
состояний раздела,24expressions/skin,109icons и освобождение Blob URL.
[Офлайн растры состояний](visual-language-states.png),
[лица](visual-language-faces.png), [сводка](visual-language-check.json).
Исправлен TOCTOU в старом тесте process cleanup: уже завершившийся child между
pid_exists и Process() больше не считается ошибкой; runtime CLI isolation не
менялась. Secret audit index/history0 findings. Checksum design tokens записан
отдельным sha256-полем, чтобы не выглядеть как API token; сканер не ослаблялся.
Private WAL-aware backup перед изменением runtime:
`data/backups/before-unified-20261111T195519`, integrity=ok.

**Выпуск04d8999 опубликован и запущен**, supervisor7668. Дождались окончания
активного C-разговора; fresh idle0, WAL backup
`data/backups/before-unified-20261111T200358`, integrity=ok. Все3 существовавших
policy byte-preserved; отдельный run/live/policy.json не создавался. Сверка
DeviceStore подтверждает сохранность прежних non-null preferences. При обновлении
профиля штатный bootstrap заполнил прежде null voice defaults и добавил
skin.expression=auto; byte-неизменность всех profile rows поэтому не заявляется.

[HTTP/runtime](unified-conversation-check.json): root/device/A/B/C, новые
JS/CSS/font/atlas200; frozen A hashes unchanged; C=gpt-live-1/idle10,
B=gpt-realtime-2.1-mini, unconfirmedLive0. Новых платных developer calls0.
Реальный ChatGPT in-app browser:192cards,10decoded SVG первой области,
Classic→Soft/24face canvases,109icons/sun search4, timer section12.
/device: настоящее лицо240×240, микрофон выключен, console errors/warnings0,
horizontal overflow0 (atlas665px). Start/provider session не запускались.
Это desktop-проверка; iPhone/ESP32/Figma отдельно не подтверждены.
Внешний вид — панель «Устройство → Экран и внешний вид», атлас `/visual-atlas.html`.
A для сравнения сохранён `/demo2/a/device`. Code rollback на4931c49 требует idle
и совместимого чтения нового skin.expression, без восстановления старых ledger
или согласий ради отката графики.


## 39. Домашняя погода: default place и продолжения диалога

Владелец сообщил: current weather получен, но «хорошо, какая погода завтра?»
вызывало ненужный вопрос о городе. Полный старый C-протокол после restart
отсутствует: native C remember=false/RAM-only; в SQLite за24h нет сообщений
provider gpt-live-1/openai:gpt-live-1. Не включали постоянную запись ради аудита.

**Воспроизведено бесплатно на коде04d8999:** plain «Какая погода?» и «А завтра?»
имели weather route; «Хорошо, какая погода завтра?», «А завтра там же?» и
«Ну там же, где и сегодня» его не имели. Погодный город не входил в стартовый
session.input и пакет Luna. Это два установленных дефекта маршрута/контекста;
дословное поведение provider в старой беседе не реконструируется как факт.

**Исправлено в выпуске этого раздела:** weather-only нормализация вводных и
связанные дата/место/свойство в RAM текущей погодной темы. Тогда weather request
хранил только тип/offset/days/weekday; в §41 контракт расширен safe place ref,
metric, timezone и каноническими датами. Произвольный prompt и личная история
туда не входят. «Там же» после завтра не превращает запрос в текущую погоду.
Другой инструмент/тема гасит эллипсис.
SettingsTools продолжает использовать сохранённое место соответствующего
DeviceStore scope; informational queries не меняют его. Никакой guessed GPS.

Live получает compact home data при старте: configured, city label, basis=
configured_device_home_not_live_gps. Координаты/чужие profiles не отправляются.
После настройки/смены места отправляется лишь изменённое thinking data;
защита current turn проверяется после await. Luna получает разрешённый
home_context, однако погодные запросы направляются в источник без Luna/CLI.
[10 диалоговых правил](../services/brain/assistant-skills.json) встроены в
Live instructions,400inventory и readiness не выданы за новые интеграции.

[Настоящий бесплатный source check](home-weather-source-check.json):
Open-Meteo current и tomorrow по существующей домашней точке получены и
валидированы; timezone присутствует.2public HTTP calls, paid0; ни координаты,
ни реальные бытовые значения не экспортированы. Это не новый Live voice E2E.
Автотесты используют настоящий Brain и WeatherClient с mock HTTP/Live provider,
включая owner exact dialogue→same city→tomorrow→same place→wind, cache и1session,
без backend/CLI jobs, без повторного геокодирования/настройки.
Финальные проверки/commit/runtime фиксируются ниже после idle deployment.

Проверки до выпуска: **1942 passed /116.45s**; финальные home/live/backend
**149/11.29s** (включают128новых диалоговых проверок).
[Машиночитаемая приёмка](home-dialogue-check.json). Изменён только weather
wrapper/контекст, startup data, prompt rules и status metadata. Модели,
WebRTC/audio, семейные ACL, ключи и квоты не менялись. Новых платных probes0;
настоящий Live voice/iPhone после этого исправления пока не подтверждён.
Перед выпуском сохранён WAL-aware backup
`data/backups/before-unified-20261111T202407`, integrity=ok, idle0.

Дополнительная проверка: погодная задача становится активной до await источника;
«Нет, завтра»/«я имел в виду завтра» корректируют период и во время загрузки.
Новая реплика отменяет актуальность старого результата; поздняя текущая погода
не публикуется как ответ на завтра. Финальный набор home/native/live **161/31.86s**,
из них134 home cases; новых платных операций0.

**Итог:** `faa41869fd40adf624edad562ff7c86eaeed6b0c` опубликован и запущен,
supervisor14700. Fresh idle0 перед restart. Последний private WAL backup
`data/backups/before-unified-20261111T202742`, integrity=ok. Сравнение с ним
подтверждает byte-preserved все существовавшие policy и profile rows:
погодное место, голоса, графические настройки и лимиты не менялись этим выпуском.
[HTTP/runtime evidence](unified-conversation-check.json): home_dialogue v1/10rules,
default configured_device_home, scoped_current_topic, live_gps=false;
root/device/A/B/C/atlas/assets200, frozen A unchanged, unconfirmedLive0.
Включён прежний C↔A, B preserved. Графический пакет04d8999 остаётся частью выпуска.

Приёмка владельцем: обновить страницу, начать новую C-беседу, спросить «какая
погода», затем «хорошо, какая погода завтра», «а ветер», «там же, где и сегодня».
Ожидается тот же сохранённый город, запрошенное завтра и source-backed карточка;
повторный запрос города не требуется. В версии этого раздела отсутствие места
вело в Setup; после §41 обычный запрос спрашивает город для разового ответа,
а Setup остаётся отдельной явной настройкой. GPS-позиция телефона не заявлена.
Это server/fixture+real free source acceptance, не новая акустическая приёмка.
Откат последнего погодного уточнения: code3627e43 после idle; до домашних
правил —04d8999; текущие ledger/согласия/семейные данные не восстанавливать
из старой копии. A всегда доступен для явного сравнительного запуска.

## 40. Журнал отладки и причины отказов погоды

По явному Owner Direct добавлен отдельный opt-in журнал A/B/C. Ранее native C
держал протокол только в RAM и очищал его при Close; content-free отчёт не позволял
проверить точные слова последней беседы. Это подтверждённый пробел диагностики.
Старую незаписанную беседу не восстановили и не выдали реконструкцию за протокол.

Реализация: `debug_journal.py` + `debug_journal_api.py`, подключение через существующие
Brain/Live/Realtime/legacy events и HTTPS gateway. Сохраняются входные гипотезы,
транскрипты ответа, структурированные результаты инструментов, отказ/ошибка,
provider event/command metadata, usage, client activity/playback transitions,
expert/model IDs и code commit. Аудиочанки, SDP, ключи, embeddings, личные prompts
и архивные context packets исключены. Повторные partial в UI собираются в один turn.

Хранение — локальный `run/debug-journal/journal.sqlite`, Windows DPAPI ciphertext
payload,7дней с настройкой1/3/7. Bounded queue512/batch32/50000rows/32MiBpayload;
ошибки/пропуски видимы, voice fail-soft, SQL/crypto вынесены в worker. Нет обещания
lossless при остановке процесса/ошибке диска. Payload-лимит не равен размеру DB+WAL.
Scope principal/client/profile epoch задаёт доверенный gateway, не браузер.
Журнал отделён от семантической памяти: `remember=false` не создаёт постоянных
memory turns, но при отдельно включённой отладке текст сохраняется в журнале.
Это указано в существующей панели **GoBot Owner Full Test → Журнал отладки**.
Там просмотр бесед/событий, выключение, срок хранения и удаление своего scope.

Погодный аудит: один новый бесплатный запрос к настроенному Open-Meteo вернул
валидный прогноз на завтра,16дней, timezone и полные значения. Это не доказывает,
почему отказала прошлая беседа. Исправлены реально найденные дефекты: WeatherError
сохраняет конкретный безопасный reason; abstained не отмечается verified-source
success; невалидный/stale payload исключается из кэша, следующий запрос пользователя
может обратиться к источнику заново. Нет автоматического retry или платного repair.

Проверки: **1960/140.14s** полный бесплатный набор, затем **81/21.83s** после
финального исключения personal preferences из provider-command журнала и записи
клиентских команд/изменений activity. Проверены opt-in/off, binding/epoch, pagination,
удаление, retention, отказ шифрования fail-soft, source-error taxonomy/cache repair,
C failure→recovery→Close, B/legacy без двойного A-логирования. Реальный Windows
DPAPI roundtrip выполнен на синтетическом тексте; в DB нет его plaintext.
Production DOM fixture проверяет просмотр/настройки/удаление журнала и отсутствие
платного автозапуска. Новых оплачиваемых вызовов в этой работе нет.
**Развёртывание:** source94d3296 опубликован и запущен после двух fresh idle0;
до включения новых полей сделан WAL backup `before-unified-20261111T210344`,
перед последним restart — `before-unified-20261111T210703`, integrity=ok.
Effective owner policy: `debug_journal_enabled=true`,7дней, только ранее bound
устройство. Изменены лишь эти два поля и revision; все экономические разрешения,
лимиты, developer grants и счётчики сохранены. Нельзя считать это новым paid grant.

[Проверка журнала](debug-journal-check.json) подтверждает enabled/retention,
реальный DPAPI fixture и реальные HTTPS403 для другого устройства/чужого Origin
при удалении. [HTTP/runtime](unified-conversation-check.json): root/device/A/B/C
и существующие assets200, frozen A bytes unchanged, activeC0/unconfirmedLive0.
UI проверен production DOM fixture, физический iPhone после развёртывания и новый
реальный голосовой диалог ещё не проверены. Наличие пустого журнала до первого
нового разговора ожидаемо; не подставлять в него старые или вымышленные реплики.

Отключение записи — checkbox в панели, уже записанное удаляется отдельной кнопкой.
Откат на старый codeFAA/5e49 после idle требует убрать из private policy новые
`debug_journal_enabled`/`debug_journal_retention_days` до старта старого strict
validator (не только выставить false). Остальные поля/usage/семейную БД не
откатывать. Шифрованный журнал не является источником памяти старого engine.

## 41. Бытовое поведение: временная погода, уточнения и проверяемые действия

Этап начат от source snapshot `fcbfeaa5271bf0fb9e1e2488faea5003ded9166b`;
прежний running code — `94d329665abece10c3829f2fb491b59cabbb5fd7`.
Итоговый код: `7649463e3b82b73b47c040ef56293cdb6ee41b4f`, локальный Git на PLAN.
Push: не выполнялся в этом этапе; коммиты сохранены на PLAN. Развёртывание: завершено; startup pin проверен через authenticated Brain status, 14 исходников совпадают с code commit; фактически запущен
`7649463e3b82b73b47c040ef56293cdb6ee41b4f`, проверен 2026-11-12T01:40:54.584825+00:00.

[Пакет поведения](behavior-library-20261111/README.md) содержит 400 расширенных
исходных сценариев и 120 диалоговых цепочек. Это спецификация с синтетическими
fixtures. Количество карточек не означает количество работающих интеграций
или прошедших runtime-проверок. Степени проверки и blockers приведены ниже.

### Погода: разовый город и сохраняемое домашнее место

Разовый запрос другого города отделён от home setup. Без указанного города
используется настроенный дом; GPS/IP не угадываются. Если home отсутствует,
инструмент задаёт один вопрос о городе для текущего ответа. Следующая реплика
продолжает исходный запрос с его датой. Несколько геокандидатов требуют выбора
номера или однозначного региона. Read-only запрос не записывает новый home;
явная настройка сохраняет owner permission, подтверждение города, проверку
источника и readback перед сообщением об успехе.

Временное место и pending находятся в bounded RAM с device/principal,
conversation, client и profile epoch scope: pending — 120 секунд, место —
600 секунд. Координаты остаются на сервере; компактный контекст содержит
label/query/opaque ref, дату, timezone и metric. Разрешённое место переиспользуется
без нового геокодирования на каждом продолжении. Смена темы/профиля и закрытие
очищают соответствующее состояние; чужой scope не принимает opaque ref.

«А завтра?», «а ветер?», «а дождь будет?», «а в Рио?» и «нет, в пятницу»
уточняют активную задачу; «дома» возвращает configured home. Фактический результат
канонизирует `evidence.weather_request`, speech и weather card. Порывы, влажность,
количество осадков и UV используются только при наличии проверенного поля.
Даты вычисляются в IANA timezone места: в fixture 2026-11-11T23:00Z «завтра»
для Сан-Паулу — 12 ноября, для Москвы — 13 ноября. Сохранены Open-Meteo daily
до 16 местных календарных дат, cache/quota/source validation, конкретные
source-error reasons и no retry. После await current/forecast проверяется
актуальность turn; отменённый результат не публикуется. Полная грамматика
абсолютных дат, hourly/history, Weather.com и сравнение двух городов не заявлены.

Код: [weather_queries.py](../services/brain/gobot/weather_queries.py),
[settings_tools.py](../services/brain/gobot/settings_tools.py),
[weather.py](../services/brain/gobot/weather.py),
[presentation.py](../services/brain/gobot/presentation.py).

### Таймеры, pending и compact library

SQLite-таймеры сохранены. Отсутствующая длительность уточняется; «таймер на пять»
спрашивает единицу, а «минут» использует одну scoped pending quantity. Pending
погашается после исполнения. «Отмени второй» привязано к фактически показанному
серверному списку по ближайшему срабатыванию: snapshot имеет TTL и client/
conversation/epoch binding. После смены темы или истечения срока нужно новое
уточнение; сохранённые таймеры при этом не удаляются. Result ID инструмента
совпадает с ID его карточки, когда она есть; abstained/unavailable не являются
успехом действия. Имена, пауза, продление и перезапуск не добавлены. Напоминания
и абсолютные будильники требуют scheduler/delivery; `due` не доказывает услышанный
сигнал при закрытом или приостановленном Safari.

Исходный `assistant-skills.json` и IDs сохранены. Companion
[behavior-library.json](../services/brain/behavior-library.json) валидируется
против inventory. Selector выбирает короткие правила, максимум четыре/1200
символов; Luna получает до 1000 символов/четырёх правил, Live startup — до
900 символов/трёх базовых правил. Полные карточки, fixtures и ответы не кладутся
в prompt. Выбранные инструкции входят в фактический input-token count Luna;
лимиты 2048 input /512 output, reasoning=none, tools=[], concurrency1 и no retry
сохранены. Каталог не предоставляет capabilities или ACL.

Полные bounded грамматики распознают неподключённые музыку, умный дом,
календарные/отложенные действия и расширенные таймеры. Registry проверяет
серверный callable; один флаг readiness из каталога/браузера не считается
исполнителем. Зарегистрированный handler ещё должен пройти routing/slots/ACL.
Цитаты, отрицания и обсуждение не исполняются. Новых внешних adapters нет.

Код: [quick_intents.py](../services/brain/gobot/quick_intents.py),
[local_tools.py](../services/brain/gobot/local_tools.py),
[behavior_library.py](../services/brain/gobot/behavior_library.py),
[skill_catalogue.py](../services/brain/gobot/skill_catalogue.py),
[live_backend.py](../services/brain/gobot/live_backend.py).

### C lifecycle, Stop/ACK и граница A

C остаётся `gpt-live-1`/client delegation с утверждённым `gpt-6-luna`;
A использует прежний STT/CLI/SpeechFormatter/TTS, B не заменён. Native transcript
и delegation идут через общий executor/operation claim. Input-end/actual-answer
gate, реальные delegation IDs и защита от позднего/исправленного ввода сохранены.
При актуальном pending «нет, спасибо» отклоняет предложение и сохраняет разговор;
без pending действуют прежние точные правила завершения. Отказ от активной погоды
очищает только задачу, а дата без активной темы вызывает уточнение домена.
End/«стоп» и idle после playback сохраняют закрытие/reset в C без новой активации;
unknown Live close не выдаётся за разрешение начать A.

В [live.js](../services/phone/dist/live.js) исправлена гонка остановки речи:
поздний `playback_cleared` ACK больше не сбрасывает признак новой входной реплики,
появившейся после локального Stop. Повторный ACK сохраняет mute/detach старого
потока и не отправляет команду обратно серверу; явный новый Stop обновляет границу
остановки. После новой реплики и предусмотренного тихого интервала воспроизведение
может возобновиться. [live_browser.cjs](../tests/live_browser.cjs) исполняет
production client с fake media/network и проверяет именно этот порядок событий,
Stop без End, открытый микрофон, отсутствие echo command и единичное закрытие.
Это unit evidence; natural barge-in, фактическое переформулирование ответа и
iPhone-акустика остаются отдельными проверками. C002 этим тестом не закрывается.

В unified A исправлены settings/timer/weather_query pending namespaces:
исходный bound owner/client, общий timer scope, pending ID и epoch сохраняются.
Отказ гасит выбранное ожидание. Реальный ASGI→Brain/SQLite fixture проверяет
quantity/unit, ordinal snapshot, decline и scope isolation при запрещённых
provider/CLI. Он не является новым legacy speech E2E и не доказывает полную
parity погодной эллипсии C↔A. Native C остаётся guest/RAM-only; device consent,
PIN и voice match не открывают личный архив. «Подробнее» не разрешает платный CLI.

Код: [live.py](../services/brain/gobot/live.py),
[brain.py](../services/brain/gobot/brain.py),
[conversation_control.py](../services/brain/gobot/conversation_control.py).

### Проверки, evidence и блокирующие зависимости

Adapter вызывает настоящие LiveManager/Brain/SettingsTools/WeatherClient/
LocalTools и SQLite; внешние Live/Luna/HTTP ответы синтетические. Observer читает
реальные события, результаты и записи; `case.expected` служит для сравнения,
а не ответом исполнителя. Отдельные scope, parser, source-validation и client
unit tests не следует суммировать как независимые выполненные сценарии каталога.

| Проверка текущего implementation commit | Итог | Evidence |
| --- | --- | --- |
| Package validation | 520 записей и JSON Schema валидны; исходные 400 IDs сохранены; 17 файлов исходного manifest совпали по SHA-256 | [VALIDATION.json](behavior-library-20261111/VALIDATION.json), [manifest.json](behavior-library-20261111/manifest.json) |
| Выбранные P0 dialogue contracts | **52 passed / 0 failed / 3 skipped / 1 xfailed из 56** | [runtime-coverage.json](behavior-library-20261111/runtime-coverage.json), [runtime-traces.json](behavior-library-20261111/runtime-traces.json) |
| Affected suites и Stop/ACK client unit | В том же полном прогоне: 28 weather-context, 24 behavior-library, 6 unified-A scope, 6 runtime regression; 54 acceptance tests passed включают 52 P0 и 2 cross-scope проверки. Production Live JS Stop/ACK fixture passed | [test_household_runtime.py](../tests/test_household_runtime.py), [test_household_legacy_scope.py](../tests/test_household_legacy_scope.py), [test_weather_query_context.py](../tests/test_weather_query_context.py), [test_behavior_library.py](../tests/test_behavior_library.py); это подмножества полного gate, не дополнительные независимые сценарии; [live_browser.cjs](../tests/live_browser.cjs) |
| Полная регрессия после последней правки | **2078 passed / 0 failed / 3 skipped / 1 xfailed; 118 subtests passed; 208.89 s** | [runtime-coverage.json](behavior-library-20261111/runtime-coverage.json), source/JUnit SHA-256; исходный XML: `run/behavior-worktree/run/household-release.xml` |
| Runtime, HTTP и сохранение состояния | 14 source hashes/loaded pin, 4 loopback health и 19 HTTPS routes проверены; served Live/unified JS совпали; frozen A, policy bytes, profile rows и usage/backend ledgers без изменений | [runtime-check.json](behavior-library-20261111/runtime-check.json) |
| Новый provider / browser / iPhone / hardware | Новые provider, настоящий браузер с audio и iPhone/ESP32 проверки: not_run. Production JS выполнялся в Node с fake media/network; Canvas — offline Skia. Это не новая акустическая приёмка | Только отдельное evidence этого этапа; иначе not_run |

Исторические реальные source/Live/Luna canaries из §§37–40 относятся к прежним
версиям и не дают `provider_verified` новому commit. `specified`, `implemented`,
`offline_pass`, `provider_verified`, `browser_verified`, `iphone_acoustic_verified`
и `hardware_verified` учитываются отдельно. Ни один gate ниже не означает,
что все 520 описаний прошли или что все их интеграции доступны.

| Case | Причина и граница проверки | Статус |
| --- | --- | --- |
| W018 | Исполнителя сравнения двух мест нет; реальный `comparison_not_implemented` проверяется без source/home effects | `blocked:not_implemented`; positive contract остаётся xfail, честный отказ не превращается в положительный pass |
| W069 | Нет интегрированного native C private-weather antecedent, предполагаемого сценарием | `blocked:not_implemented`; fixture grant не заменяет production authorization; обычная epoch/client isolation проверяется отдельно |
| C004 | Нет персональной calendar integration/pending в native C, требуемых исходным состоянием | `blocked:not_implemented`; общий scope reset не является полным private-calendar acceptance |
| C002 | Server transcript и Stop/ACK unit не доказывают естественное перебивание, остановку фактического playback и переформулирование | `blocked:client_evidence_required`; нужен соответствующий клиентский playback/voice trace |

Новые проверки: [test_household_behavior_acceptance.py](../tests/test_household_behavior_acceptance.py),
[household_acceptance_adapter.py](../tests/household_acceptance_adapter.py),
[test_household_runtime.py](../tests/test_household_runtime.py),
[test_household_legacy_scope.py](../tests/test_household_legacy_scope.py),
[test_weather_query_context.py](../tests/test_weather_query_context.py),
[test_behavior_library.py](../tests/test_behavior_library.py).

Backup/idle и deployment evidence: `data/backups/before-unified-20261111T223119` (SQLite online backup с WAL, integrity_check=ok); перед остановкой шесть activity/finalization counters равны 0. Перезапуск выполнен canonical manage.py/web.py; [runtime-check.json](behavior-library-20261111/runtime-check.json).
Сверка private policy, profile rows, ledger и frozen A bytes:
policy bytes, device-profile rows и шесть accounting/profile databases сравнены без экспорта содержимого; совпали. Frozen A assets совпали с прежним manifest. [state-preservation.json](behavior-library-20261111/state-preservation.json). Подтверждённые новые платные вызовы этого этапа:
**0**; внешние IO в тестах синтетические, после deployment usage/backend ledgers совпали с предшествующим снимком. Старые разрешения/счётчики не обнуляются.

</details>
