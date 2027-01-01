# Sophia v422: landscape clock and home weather

Owner approved app-only installation on the enrolled Spotpear on 29 November.
This supersedes the earlier no-flash constraint for this candidate. It does not
authorize paid developer conversations, new quotas, NVS/OTA/partition writes.

## Candidate and preserved paths

Baseline is exact installed `0.4.21-dev-sophia-timer-v4`, SHA256
`2e0898e708728973561f3920ddcbebc3c744a488bbf8cac95c72b62891edd68b`.
Candidate is `0.4.22-dev-sophia-standby-v4`, SHA256
`262a3137094fc7c9af4eacd6e0bfb616639522ff08a9944eb28d6a1f7e069644`,
3,715,040 bytes, with 413,728 bytes free in the preserved app slot.
The app descriptor and esptool full-image checksum/hash were verified.

`prepare_sophia_standby_v422.py` checks every v421 baseline source, SDK config,
app and protected binary before making an independent private copy. Nine source
paths change, including two new headers. Capture, ES8311, AEC, WakeNet/Sophia,
touch/Stop/Mute, playback receipts, codec, dependencies and models stay unchanged.
The Sophia model remains embedded exactly once. No new framebuffer is allocated.

The local numeric atlas is generated from the project's OFL Noto Sans by
`standby_digit_assets.py`, using canonical LF bytes for stable source hashes.
Date and existing face/icon assets remain unchanged. Day/night landscape is
local vector code, not an Image API request or a claim about cloud cover.

## Presentation protocol

Firmware advertises integer `hello.host_stream.standby_display=1`. Old firmware
gets no new display controls and starts no standby weather polling.
The Gateway sends a separate `standby_capabilities` message to existing B_WS.

`gobot_host_standby` is accepted only for the current HOST v2 session_id/epoch:

| Field | Bound |
|---|---|
| revision | integer 1..2^32-1, strictly increasing per transport |
| utc | integer epoch seconds 1,700,000,000..4,102,444,800 |
| utc_offset_minutes | integer -840..840 |
| weather_available | boolean |
| temperature_tenths | integer -1000..700 |
| weather_icon | 0 sun, 1 partial cloud, 2 cloud, 3 rain, 4 snow, 5 storm, 6 fog, 7 unknown |
| observed_at | integer epoch seconds, within utc-1800..utc+300 if weather is available |

Unavailable weather has temperature=0, icon=7 and observed_at=0; zero is never
displayed as an invented temperature. There are no URLs, instructions, profile
IDs, coordinates, actions or voice rights in this packet.

Clock advances locally on monotonic time between snapshots. Weather disappears
after 30 minutes from observation; an unconfirmed clock expires after 48 hours
without host updates. Reconnect resets the revision fence and invalidates weather.
Only Ready/idle Clock is replaced. Listening, Thinking, Speaking, Mute, faults,
admission notices and timers retain their original priority and handlers.

`gobot_host_standby_ack` carries revision, rendered boolean and the existing
native_framebuffer_invalidated/unchanged evidence after the actual renderer
callback. Gateway and Brain reject stale/malformed ACKs. This is not LCD DMA or
human visibility proof and grants no audio authority.

## Brain and source budget

`DirectStandby` uses the existing exact device-home profile, settings/skills and
WeatherClient source/cache. One bounded background task publishes a snapshot
at most once a minute; current weather is refreshed at most every 15 minutes.
Existing source rate limits remain in force. A source failure waits for the next
scheduled interval, without a rapid retry loop. Current voice work never waits
for weather IO. The task stops on detach/revocation, rechecks the home/profile
after IO and cannot publish an old city's result. No forecast becomes current
weather. Clock fallback uses the existing archive-policy timezone if available.

No paid voice session, response, STT, CLI or generation is opened for this screen.
All display diagnostics use the existing opted-in encrypted journal. Image
delivery during expert narration is still a separate unfinished native path;
this firmware does not pretend to support a JPEG decoder/render ACK.

## Tests, installation and recovery

Native C++ clock/state tests, actual control/ACK methods and the actual renderer
were run on the existing builder with ASan/UBSan. A raster preview with real
installed glyph/icon assets was inspected; this is not a photo of the device.
The pinned cached ESP-IDF image built offline with 2 CPUs, 4 GiB, two jobs and
a 30-minute timeout, with a disk reserve watchdog. Other projects were untouched.

`tools/sophia_standby_app_install.py` pins the exact v421/v422 pair and metadata
chain before calling the unchanged core installer. Both forward and rollback
files are checked offline. The install orchestrator separately requires current
runtime/HEAD, idle services, owned Gateway, factory backups, exact USB MAC,
16 MiB flash and unchanged security state. It pauses only Gateway, observes
owner Mute, then verifies the current ROM app and partition/OTA metadata.

Only the app at 0x20000 can be written. Durable one-write markers prevent an
uncertain write from being automatically repeated. The target is ROM-verified,
partition/OTA bytes are compared and new UART version/Wi-Fi/enrollment/idle are
checked before Gateway is restarted. NVS is neither read nor written. Recovery
reverses this exact image pair under the same core gates; no old live database
or financial ledger is restored. Physical acceptance is recorded separately in
CURRENT_STATUS and the installation evidence, never inferred from a built bin.
