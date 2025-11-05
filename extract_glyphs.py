import json
import sys
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

if __name__ == '__main__':

    if len(sys.argv) < 2:
        print("Please supply the OTF file as a command line argument")
        sys.exit(1)

    otf_file = pathlib.Path(sys.argv[1])

    if not otf_file.exists():
        print(f'The file {otf_file} does not exist')
        sys.exit(1)

    # Load the font file
    font = TTFont(otf_file)
    glyph_data = {}

    # Get the glyph set
    glyph_set = font.getGlyphSet()

    # Iterate through each glyph in the glyph set
    for glyph_name in glyph_set.keys():
        # Create a recording pen to capture the drawing operations
        pen = RecordingPen()

        # Draw the glyph onto the pen to extract its contours
        glyph_set[glyph_name].draw(pen)

        # Get the recorded operations
        operations = pen.value

        # Convert operations to a serializable format
        serializable_ops = []
        for op_type, op_args in operations:
            # Convert tuples to lists for JSON serialization
            serializable_ops.append({
                'operation': op_type,
                'points': [list(point) if isinstance(point, tuple) else point for point in op_args]
            })

        glyph_data[glyph_name] = serializable_ops

    # Write to JSON file
    output_file = 'output' / pathlib.Path(otf_file.stem + '_glyphs.json')
    with open(output_file, "w") as json_file:
        json.dump(glyph_data, json_file, indent=4)

    print(f"Glyph data written to {output_file}")
    font.close()    
