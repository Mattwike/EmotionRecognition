import polars as pl
import os

class audio:
    audio_codes = {
        "01" : "neutral",
        "02" : "calm",
        "03" : "happy",
        "04" : "sad",
        "05" : "angry",
        "06" : "fearful",
        "07" : "disgust",
        "08" : "surprised"
    }
    def create_csv(self, file_path: str, save_path: str) -> None:
        """
        Create a CSV file mapping audio file names to their corresponding emotion labels.

        Parameters:
        file_path (str): Path to the directory containing audio files.
        save_path (str): Path to save the generated CSV file.
        """
        
        datafames = []

        for file in os.listdir(file_path):
            if file.endswith(".wav"):
                emotion_code = file.split("-")[2]
                actor = file.split("-")[6]
                emotion_label = self.audio_codes.get(emotion_code, "unknown")
                data = pl.DataFrame({
                    "path": [os.path.join(file_path, file)],
                    "file_name": [file],
                    "emotion": [emotion_label],
                    "emotion_code": [emotion_code],
                    "actor": [actor]
                })

            datafames.append(data)
        data = pl.concat(datafames)
        if not os.path.exists(save_path):
            data.write_csv(save_path)
        else:
            data.write_csv(save_path)

        print(f"CSV file created at: {save_path}")

audio_processor = audio()
audio_processor.create_csv("audioData/audioSamples", "audioData/audio_data.csv")
        