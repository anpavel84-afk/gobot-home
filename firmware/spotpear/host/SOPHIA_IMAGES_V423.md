# Native answer images — v423

Successor of installed `0.4.22-dev-sophia-standby-v4`, not another Brain or
voice engine. The existing two-stage Visual Composer already produces real
assets during ordinary and authorized expert answers. Previously the Gateway
reported `device_visual_protocol_missing`; the native LCD had no asset path.

Candidate: **0.4.23-dev-sophia-images-v1**, SHA256
`b42116e8112d58f204b208220be41785d14a351102e766c0a50878c414ae6d49`,
3,719,824 bytes. Actual installation/physical acceptance is in CURRENT_STATUS,
not implied by this build manifest.

## Delivery and ownership

The native hello must negotiate integer `image_display=1`. Older firmware
retains the face and diagnostic reason. Brain's existing `turn_started` event
owns a visual interaction; a transcription fragment is not a new task. Gateway
allows at most two distinct images per turn, takes only the first gallery asset,
and only accepts a 64-character hexadecimal cache ID in that turn's frame.

The Gateway reads the existing authenticated loopback Brain `device.jpg`
endpoint. No remote image URL, API key, consent, instruction or action is passed
to ESP. Pillow validates/re-encodes a cached JPEG (maximum 65,536 bytes) to a
240×240 baseline JPEG without metadata. Photos cover the screen; `contain`
content fits a 164×164 inner square so diagram corners survive the round LCD.
Existing source attribution remains in the presentation/browser; this patch
does not add an on-device gallery/source browser.

An independent task sends begin, numbered chunks and end through the existing
TLS/enrollment/HOST-scoped WebSocket. Each chunk contains at most 1,536 JPEG
bytes / 2,048 base64 characters, remains under the existing control-frame bound,
releases the send lock, then yields 20 ms to audio/Stop traffic. No voice state,
tool, permission or financial gate is controlled by these display commands.

Native `gobot_host_image_context` supplies a local context counter and accepting
flag. Only thinking/speaking accepts assets. Listening, standby, mute, offline
or a higher-priority timer/notice clears the picture and advances the fence.
An old context or non-increasing transfer revision cannot display an old asset.
A new transport clears buffers and resets transfer revisions while advancing
the local context. A new question/Stop/transport loss cancels the Gateway task.
Server correction 86c973b retains the current turn's frame across a native Ready
gap between responses, while cancelling its old-context transfer. On a later
accepting context it reads/re-delivers the same local asset; this is never a
new paid generation attempt. A real new activation/followup/turn/Stop still
invalidates the frame. This pause/recovery was replayed on the physical v423.

Native stages a bounded JPEG in PSRAM, validates sequence, full size, CRC32,
baseline SOF segment bounds and exact 240×240 dimensions. It uses the already
pinned Espressif JPEG decoder, allocates a new RGB565 buffer, and swaps only
after successful decoding. Peak image allocations are bounded by two 115,200
byte pixel buffers plus 65,536 JPEG bytes (decoder scratch is additional).
Transfer deadline is 15 seconds. A failed refinement retains a valid Stage 1;
no valid image means the existing face, without an image-error card.

`decoded` is not `rendered`. A rendered ACK comes only after actual native
framebuffer invalidation/unchanged callback. Gateway checks transport/context/
revision; Brain checks current non-cancelled authorized turn and exact frame
before marking `visual_presented`, once. This is not panel DMA or human sight.
Missing ACK is unconfirmed, never an automatic retry.

## Diagnostics, costs, validation and rollback

Loading/sent/decode/render/failure and decode duration use the existing opted-in
DPAPI journal, without JPEG, raw audio, upstream error text or credentials.
Existing Wikimedia/cache/generation policy, consent, quotas and ledger remain
unchanged. This implementation itself opens no model or generation request.
Developer validation uses mocks, native ASan/UBSan and a finite local hardware
peer. The hardware peer can show a synthetic image then an unexpired cached
public-source photograph during a short local tone; it cannot call OpenAI or
pretend this is a real expert answer. Physical acceptance is separate.

Build uses the same pinned ESP-IDF 6.0.1 Docker image, offline/2 CPU/4 GiB,
two jobs and a disk reserve. Managed components are mounted read-only from the
verified baseline to avoid a duplicate vendor tree on the full builder disk.
1719 other main source files, locked SDK and embedded Sophia model are checked.
The initial compile exposed a wrong assumption about the existing C-string
helper; it was fixed and actual handler ASan tests added. Subsequent reviewed
builds added JPEG boundary checks and reconnect revision reset. No failed
candidate was installed; no checks were disabled.

`tools/sophia_images_app_install.py` pins this exact app, v422 predecessor,
source/build/install manifests and the unchanged app-only installer core.
Forward/rollback files-only checks precede ROM identity/security/backup/Mute/
idle gates. App-only write at 0x20000; no NVS/assets/partition/OTA/other-slot write.
Durable one-write markers prevent blind retries. Reverse this exact pair to
restore v422 under the same maintenance gates; do not restore live databases
or expense ledgers. CURRENT_STATUS links the actual installation receipt.
