import asyncio
import os
from aiohttp import web
import main as core

async def run():
    port = int(os.environ.get("PORT", "20000"))
    app = core.create_web_app()
    runner = web.AppRunner(app, access_log=None)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"Guild Glory dashboard listening on 0.0.0.0:{port}", flush=True)
    # Resume saved team/account workers in the background without the interactive terminal wizard.
    try:
        count = await core._load_and_start_existing_bots()
        print(f"Background workers started: {count}", flush=True)
    except Exception as exc:
        print(f"Background worker autoload warning: {exc}", flush=True)
    try:
        await asyncio.Event().wait()
    finally:
        for task in list(core.bot_state.account_workers.values()):
            task.cancel()
        await runner.cleanup()

if __name__ == "__main__":
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        pass
