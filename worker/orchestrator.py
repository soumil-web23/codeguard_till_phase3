import docker
import asyncio

def orchestrate_container(image, command, volumes, network_mode="none"):
    try:
        client = docker.from_env()

        print(f"Starting container {image}...")

        container = client.containers.run(
            image=image,
            command=command,
            volumes=volumes,
            network_mode=network_mode,
            detach=True,
            remove=False  # Keep it to inspect logs if needed, but watch out for cleanup
        )

        return container
    except Exception as e:
        print(f"Failed to start container: {e}")
        return None

async def wait_for_container(container):
    print(f"Waiting for container {container.id} to finish...")
    
    # We use a loop with sleep to allow async context switching if needed in future
    # But for now, simple blocking wait in a thread is okay OR internal docker wait
    # docker-py wait() is blocking. To keep our main loop responsive, we might want to run this in executor
    # For MVP phase, let's just stick to blocking wait inside the worker task as per requirements.
    
    result = container.wait()
    exit_code = result.get("StatusCode")
    
    print(f"Container {container.id} exited with code: {exit_code}")

    if exit_code != 0:
        print("------------- CONTAINER LOGS -------------")
        print(container.logs().decode('utf-8'))
        print("------------------------------------------")
    
    # Cleanup as per requirement (Watchdog handles failures, but we remove successful ones?)
    # Intern A requirement: "Watchdog cleans up". But Intern B code had "container.remove()".
    # Let's keep cleanup here for now to avoid clutter.
    try:
        container.remove()
        print("Container removed.")
    except Exception as e:
        print(f"Error removing container: {e}")

    return exit_code
