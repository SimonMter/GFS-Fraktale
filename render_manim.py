import sys
import subprocess
import os

def render_manim_scene(scene_class_name: str, quality: str, manim_file: str = "main.py"):
    """
    Renders a Manim scene to a video with specified quality using a single command.

    Args:
        scene_class_name: The name of the Manim scene class to render (e.g., 'UnendlichesKuestenParadoxon').
        quality: The rendering quality ('low' or 'high').
        manim_file: The Python file containing the Manim scene. Defaults to "main.py".
    """
    # Check if the Manim script file exists in the current directory
    if not os.path.exists(manim_file):
        print(f"Error: Manim script file '{manim_file}' not found in the current directory.")
        print("Please ensure 'main.py' is in the same directory as this script, or update 'manim_file' path.")
        sys.exit(1)

    # Determine the quality flag for the Manim command
    quality_flag = ""
    if quality.lower() == "low":
        quality_flag = "-ql"  # Low quality flag for Manim
    elif quality.lower() == "high":
        quality_flag = "-qh"  # High quality flag for Manim
    else:
        print(f"Error: Invalid quality setting '{quality}'. Please use 'high' or 'low'.")
        sys.exit(1)

    # Construct the Manim command with the correct argument order:
    # manim [global_args] <file_to_render> <SceneName>
    # Correcting the command to pass the file name first, then the scene class name.
    command = ["manim", "-p", quality_flag, manim_file, scene_class_name]

    print(f"Executing Manim command: {' '.join(command)}")

    try:
        # Execute the Manim command
        process = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        print("\nManim rendering process completed successfully!")
        print("\n--- Manim Stdout ---")
        print(process.stdout)
        print("\n--- Manim Stderr ---")
        print(process.stderr)

    except FileNotFoundError:
        print("Error: 'manim' command not found.")
        print("Please ensure Manim is installed and its executable is accessible in your system's PATH.")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error during Manim rendering (Exit code: {e.returncode}):")
        print("\n--- Manim Stdout ---")
        print(e.stdout)
        print("\n--- Manim Stderr ---")
        print(e.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 render_manim.py <ClassName> <low/high>")
        print("Example: python3 render_manim.py UnendlichesKuestenParadoxon low")
        sys.exit(1)

    class_name_arg = sys.argv[1]
    quality_arg = sys.argv[2]

    manim_script_path = "main.py" 

    render_manim_scene(class_name_arg, quality_arg, manim_script_path)