"""Install or restore only the approved exact Sophia v423/v424 application pair.

The unchanged V4 core retains UART/ROM checks, partition and OTA verification,
private reports, the durable one-write marker and app-only address 0x20000.
This validator independently pins both images, the source/build provenance and
the core before importing it. A changed manifest cannot authorize another bin.
The original source manifest stays source-only; build evidence is a separate
install manifest. Ordinary forward and reverse operations preserve owner Mute.

--files-only uses no hardware. Actual execution also requires an external idle,
owned-Gateway maintenance and fresh board identity/security/backup preflight;
this low-level installer does not claim those orchestration checks. No NVS,
inactive slot, assets, grants, model calls or automatic retry are supported.
"""
from pathlib import Path
import hashlib
import importlib.util
import json


ROOT = Path(__file__).resolve().parents[1]
CORE_PATH = ROOT/'tools/sophia_v4_app_install.py'
CORE_SHA = 'a0e6c9509d6d6d14b62f66de150c9e2adb44ba4695c071f99d984c1fb1d89a32'
PREDECESSOR_VERSION = '0.4.23-dev-sophia-images-v1'
PREDECESSOR_SHA = 'b42116e8112d58f204b208220be41785d14a351102e766c0a50878c414ae6d49'
PREDECESSOR_BYTES = 3719824
PREDECESSOR_MANIFEST = ROOT/'firmware/spotpear/host/sophia_images_v423_install_manifest.json'
PREDECESSOR_MANIFEST_SHA = '8c0219ddccff9b0904e8f15a9728145d41a3c365220e9b69b293cbf7dde14501'
SOURCE_MANIFEST = ROOT/'firmware/spotpear/host/sophia_standby_v424_manifest.json'
SOURCE_MANIFEST_SHA = '18fd7cda76466545a6b157a8668a4301ead8b406d59b111daf62f36820ce2a83'
INSTALL_MANIFEST = ROOT/'firmware/spotpear/host/sophia_standby_v424_install_manifest.json'
INSTALL_MANIFEST_SHA = '7c09984500fa47eb08c5770448874a3efe3be5c39728a31b6b127c137d44da1a'
BUILD_REPORT_SHA = '96d7745c650009d39f3e157964a4d4f6efeb83b37f9fafcabb0be8fdadae88af'
CANDIDATE_VERSION = '0.4.24-dev-standby-safe-v1'
CANDIDATE_SHA = '7e79eea64f5cf02ecc8bd5c592b47727ca9b780ef937bc2d92b425ee910a4efc'
CANDIDATE_BYTES = 3719888


def checked_bytes(path, expected, reason):
    path = Path(path)
    if not path.is_file() or path.is_symlink() or path.stat().st_size > 131072:
        raise ValueError(reason)
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(reason)
    return raw


# Verify before execution, including when a caller only imports this wrapper.
# Execute the exact bytes just hashed; importing from the path again would open
# a second version of the file if it were replaced between the two reads.
_core_source = checked_bytes(CORE_PATH, CORE_SHA, 'core_installer_integrity_failed')
_spec = importlib.util.spec_from_file_location('sophia_standby_safe_install_core', CORE_PATH)
core = importlib.util.module_from_spec(_spec)
exec(compile(_core_source, str(CORE_PATH), 'exec'), core.__dict__)
del _core_source


def install_contract():
    return {
        'schema': 'sophia-standby-v424-install-v1',
        'source_manifest_sha256': SOURCE_MANIFEST_SHA,
        'parent_manifest_sha256': PREDECESSOR_MANIFEST_SHA,
        'core_installer_sha256': CORE_SHA,
        'build_report_sha256': BUILD_REPORT_SHA,
        'baseline_version': PREDECESSOR_VERSION,
        'baseline_app_sha256': PREDECESSOR_SHA,
        'baseline_app_size': PREDECESSOR_BYTES,
        'candidate_version': CANDIDATE_VERSION,
        'candidate_app_sha256': CANDIDATE_SHA,
        'candidate_app_size': CANDIDATE_BYTES,
        'app_offset': '0x20000',
        'app_slot_capacity': 0x3f0000,
        'model': 'wn10_sophia',
        'detector_mode': 'DET_MODE_95',
        'non_app_write_allowed': False,
        'automatic_retry': False,
        'physical_acceptance': False,
    }


def validate_images(args):
    checked_bytes(CORE_PATH, CORE_SHA, 'core_installer_integrity_failed')
    previous = json.loads(checked_bytes(PREDECESSOR_MANIFEST,
        PREDECESSOR_MANIFEST_SHA, 'verified_predecessor_manifest_changed'))
    source = json.loads(checked_bytes(SOURCE_MANIFEST,
        SOURCE_MANIFEST_SHA, 'verified_source_manifest_changed'))
    manifest = json.loads(checked_bytes(args.manifest,
        INSTALL_MANIFEST_SHA, 'verified_install_manifest_changed'))
    if manifest != install_contract():
        core.fail('manifest_not_exact_approved_images_image')
    if (previous.get('candidate_version') != PREDECESSOR_VERSION or
            previous.get('candidate_app_sha256') != PREDECESSOR_SHA or
            previous.get('candidate_app_size') != PREDECESSOR_BYTES):
        core.fail('verified_predecessor_identity_changed')
    source_fields = ('baseline_version', 'baseline_app_sha256', 'baseline_app_size',
                     'candidate_version', 'parent_manifest_sha256', 'app_offset',
                     'app_slot_capacity', 'model', 'detector_mode')
    if any(source.get(key) != manifest[key] for key in source_fields):
        core.fail('verified_source_lineage_changed')
    if (args.current_sha == args.target_sha or
            {args.current_sha, args.target_sha} != {PREDECESSOR_SHA, CANDIDATE_SHA}):
        core.fail('images_must_be_exact_v423_and_approved_v424')
    current = core.app_info(args.current_image, args.current_sha)
    target = core.app_info(args.target_image, args.target_sha)
    for info in (current, target):
        predecessor = info['sha256'] == PREDECESSOR_SHA
        if (info['version'] != (PREDECESSOR_VERSION if predecessor else CANDIDATE_VERSION) or
                info['bytes'] != (PREDECESSOR_BYTES if predecessor else CANDIDATE_BYTES)):
            core.fail('app_manifest_identity_mismatch')
    if current['version'] != args.expected_current_version:
        core.fail('expected_current_version_mismatch')
    return {
        'current': current, 'target': target,
        'direction': 'restore_verified_predecessor' if args.target_sha == PREDECESSOR_SHA else 'install_candidate',
        'manifest_sha256': INSTALL_MANIFEST_SHA,
        'source_manifest_sha256': SOURCE_MANIFEST_SHA,
        'parent_manifest_sha256': PREDECESSOR_MANIFEST_SHA,
        'build_report_sha256': BUILD_REPORT_SHA,
        'installer_sha256': core.sha256(Path(__file__)),
        'core_installer_sha256': CORE_SHA,
        'board_identity_security_checked_by_installer': False,
        'factory_backups_checked_by_installer': False,
    }


def perform(args):
    original_uart_status = core.uart_status

    def unmuted_uart_status(port, expected_version):
        state = original_uart_status(port, expected_version)
        if state.get('muted') != '0':
            core.fail('owner_mute_deployment_deferred')
        return state

    core.uart_status = unmuted_uart_status
    try:
        return core.perform(args, validator=validate_images,
                            recovery_direction='restore_verified_predecessor')
    finally:
        core.uart_status = original_uart_status


def parser():
    value = core.parser()
    value.description = __doc__
    value.set_defaults(manifest=INSTALL_MANIFEST)
    return value


if __name__ == '__main__':
    try:
        perform(parser().parse_args())
    except Exception as error:
        print(json.dumps({'status': 'BLOCKED_OR_FAILED', 'error_type': type(error).__name__,
            'reason': str(error) if isinstance(error, ValueError) else 'inspect_private_report',
            'automatic_retry': False}), flush=True)
        raise SystemExit(1)
