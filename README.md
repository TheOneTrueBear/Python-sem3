# Python-sem3

For at køre Camera.py skal picamzero installeres på raspberry Pi'en 

Disse to commands skal benyttes til at installere picamzero
sudo apt update
sudo apt install python3-picamzero

Guide til at montere kameraret på Pi'en:
https://projects.raspberrypi.org/en/projects/getting-started-with-picamera/0

Guide til at montere Sensoren på Pi'en:
https://learn.voltaat.com/tutorials/how-to-use-ultrasonic-sensor-with-raspberry-pi-5

For at køre de to scripts kan der benyttes en SSH til at tilkoble en computer til pi'en
Herfra navigeres til Pi'ens Desktop med cd [Desktop] 
der skrives: 

python [Scriptnavn.py]

Kommand til at tjekke om scriptet ligger i filen:

ls

For at lave en ny fil

touch [filnavn.py]
