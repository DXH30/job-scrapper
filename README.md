# Project Real CV Generator, Linkedin Submit Automator
# Step
1. Buat Virtual Environment dengan python venv
```bash
python -m venv .venv
source .venv/bin/activate
```
2. Ambil parameter dan taruh di url, kemudian di get, ambil email hr nya buat dikirimin CV
Tanggal Buka Loker
Country
Jenis Remote atau Onsite
```
https://www.linkedin.com/jobs/search?trk=guest_homepage-basic_guest_nav_menu_jobs&position=1&pageNum=0&keywords=devops
```
Daerah : US remote, AU remote, SG remote, ID Hybrid
3. Cari yang ada paramter trackingId, ambil kemudian get, ambil deskripsi nya
```
https://www.linkedin.com/jobs/view/devops-at-trace3-4034610407?position=1&amp;pageNum=0&amp;refId=xZbaD%2B9m87w6O5EQZyFmUQ%3D%3D&amp;trackingId=xXrjONn9wOxdu84whLLwQQ%3D%3D
```
4. Dari deskripsi, di compile dan digabungkan dengan existing prompt, buat CV dan Resume yang menyesuaikan form tersebut

5. Hasil text nya konversi ke pdf

6. Jadikan csv, atau masukkan ke db, kemudian di reasesment kembali untuk di auto submit
