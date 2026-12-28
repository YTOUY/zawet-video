from video import render, Image, Path, json, tempfile, subprocess
import unittest


class TestRender(unittest.TestCase):
    def test_movie(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            Image.new("RGB",(640,360),"green").save(root/"one.png")
            plan=root/"plan.json"
            target=root/"test.mp4"
            plan.write_text(json.dumps({"format":"vertical","slides":[
                {"image":"one.png","seconds":1,"caption":"Пример"},
                {"image":"one.png","seconds":1,"zoom":False}]}))
            render(plan,target,"C:/Windows/Fonts/arialbd.ttf" if Path("C:/Windows/Fonts").exists() else "DejaVuSans.ttf")
            info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(target)]))["streams"][0]
            self.assertEqual((info["width"],info["height"],float(info["duration"])),(1080,1920,2.0))
            

