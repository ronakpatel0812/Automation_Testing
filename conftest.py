import pathlib
import pytest
import tomllib
from pathlib import Path
from playwright.sync_api import Browser, sync_playwright
import allure

CONFIG_PATH = pathlib.Path(__file__).parent / "config.toml"


@pytest.fixture(scope="session")
def config():
    """Load shared test configuration from config.toml."""
    with CONFIG_PATH.open("rb") as config_file:
        return tomllib.load(config_file).get("settings", {})


@pytest.fixture(scope="session")
def base_url(config):
    """Provide the base URL from configuration."""
    return config["url"]


@pytest.fixture(scope="session")
def browser():
    """Launch a Playwright browser for the test session."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            args=["--start-maximized"],
        )
        yield browser
        browser.close()
        playwright.stop()


@pytest.fixture
def page(browser: Browser, base_url, request, capsys):
    """Provide a fresh Playwright page for each test.

    This fixture yields a page and handles standard teardown, ensuring captured prints
    are attached. The makereport hook handles the failure screenshots/videos for direct embedding.
    """
    artifacts_root = Path(request.config.rootpath) / "artifacts"
    artifacts_root.mkdir(exist_ok=True)

    # Per-test video folder
    test_video_dir = artifacts_root / request.node.name
    test_video_dir.mkdir(exist_ok=True)

    context = browser.new_context(no_viewport=True, record_video_dir=str(test_video_dir))
    page = context.new_page()
    page.goto(base_url)

    yield page

    # Post-test cleanup (runs if not already closed early on failure)
    video_path = None
    try:
        if page.video:
            video_path = page.video.path()
    except Exception:
        pass

    try:
        page.close()
        context.close()
    except Exception:
        pass

    # Determine if this test run failed (setup or call phase)
    rep_call = getattr(request.node, "rep_call", None)
    rep_setup = getattr(request.node, "rep_setup", None)
    failed = (rep_call and rep_call.failed) or (rep_setup and rep_setup.failed)

    # If the test passed, delete the recorded video to save space
    if video_path:
        try:
            video_file = Path(video_path)
            if video_file.exists():
                if not failed:
                    video_file.unlink()
        except Exception as e:
            print(f"Failed to delete video for passing test: {e}")

    # Clean up empty video directory
    try:
        if test_video_dir.exists() and not any(test_video_dir.iterdir()):
            test_video_dir.rmdir()
    except Exception:
        pass

    # Capture print statements (stdout/stderr) for ALL test runs (passed or failed)
    captured = capsys.readouterr()
    if captured.out:
        allure.attach(
            captured.out,
            name="stdout",
            attachment_type=allure.attachment_type.TEXT
        )
    if captured.err:
        allure.attach(
            captured.err,
            name="stderr",
            attachment_type=allure.attachment_type.TEXT
        )


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Hook to store the results of each test phase and attach artifacts directly to the test case on failure."""
    outcome = yield
    report = outcome.get_result()
    # Save report to item so fixtures can access test outcome
    setattr(item, f"rep_{report.when}", report)

    # Attach screenshot, video, and error details directly to the test result body on failure
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            try:
                artifacts_root = Path(item.config.rootpath) / "artifacts"
                artifacts_root.mkdir(exist_ok=True)

                # 1. Capture screenshot and attach directly to the test result
                screenshot_bytes = page.screenshot()
                allure.attach(
                    screenshot_bytes,
                    name="failure_screenshot",
                    attachment_type=allure.attachment_type.PNG
                )
                # Also save locally under artifacts/ for archiving
                screenshot_path = artifacts_root / f"{item.name}.png"
                screenshot_path.write_bytes(screenshot_bytes)

                # 2. Get video path and close page/context early to finalize video file on disk
                video_path = None
                try:
                    if page.video:
                        video_path = page.video.path()
                except Exception:
                    pass

                context = page.context
                try:
                    page.close()
                    context.close()
                except Exception:
                    pass

                # 3. Attach finalized video file directly to the test result
                if video_path:
                    video_file = Path(video_path)
                    if video_file.exists():
                        allure.attach.file(
                            str(video_file),
                            name="failure_video",
                            attachment_type=allure.attachment_type.WEBM
                        )
                        # Copy the video file to artifacts/ for permanent storage
                        dest_video = artifacts_root / f"{item.name}.webm"
                        import shutil
                        shutil.copy(str(video_file), str(dest_video))

                # 4. Attach traceback details directly to the test result
                if report.longreprtext:
                    allure.attach(
                        report.longreprtext,
                        name="error_details",
                        attachment_type=allure.attachment_type.TEXT
                    )
            except Exception as e:
                print(f"Failed to capture failure artifacts in makereport hook: {e}")
