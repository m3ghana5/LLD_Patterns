class VideoLoader:
    def load(self, file): print(f"Loading {file}")

class AudioMixer:
    def mix(self): print("Mixing audio track")

class Encoder:
    def encode(self, out): print(f"Exporting video as {out}")

class VideoFacade:
    def __init__(self):
        self.loader = VideoLoader()
        self.mixer = AudioMixer()
        self.encoder = Encoder()

    def produce(self, infile, outfile):
        self.loader.load(infile)
        self.mixer.mix()
        self.encoder.encode(outfile)

VideoFacade().produce("movie.mp4", "final_render.mp4")
