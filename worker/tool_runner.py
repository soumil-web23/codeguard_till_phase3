import os

def get_trivy_container_spec(job_uuid: str):
    # Paths relative to the project root where worker runs
    base_path = os.path.join(".", "storage", job_uuid)
    code_dir = os.path.join(base_path, "code")
    report_dir = os.path.join(base_path, "reports")
    trivy_cache_dir = os.path.join(".", "storage", "trivy-cache") # Shared cache

    if not os.path.exists(code_dir):
        # Should have been unzipped by workspace manager
        raise FileNotFoundError(f"Source directory not found: {code_dir}")

    os.makedirs(report_dir, exist_ok=True)
    os.makedirs(trivy_cache_dir, exist_ok=True)

    image = "aquasec/trivy:latest"

    # Trivy command to scan the /code directory and output JSON
    command = [
        "fs",
        "--format", "json",
        "--output", "/report/trivy.json",
        "/code"
    ]

    # Volumes mapping
    volumes = {
        os.path.abspath(code_dir): {
            "bind": "/code",
            "mode": "ro"
        },
        os.path.abspath(report_dir): {
            "bind": "/report",
            "mode": "rw"
        },
        os.path.abspath(trivy_cache_dir): {
            "bind": "/root/.cache/trivy",
            "mode": "rw"
        }
    }

    return image, command, volumes
