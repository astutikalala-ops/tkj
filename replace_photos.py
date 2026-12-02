from pathlib import Path
import re
root=Path('/mnt/data/sitework2')
# Genuine camera photographs from Pexels (free-use pages; credits recorded below).
pexels={
 'network':'https://images.pexels.com/photos/442150/pexels-photo-442150.jpeg?cs=srgb&dl=pexels-field-engineer-147254-442150.jpg&fm=jpg',
 'cables':'https://images.pexels.com/photos/6804585/pexels-photo-6804585.jpeg?cs=srgb&dl=pexels-cottonbro-6804585.jpg&fm=jpg',
 'iot':'https://images.pexels.com/photos/35652454/pexels-photo-35652454.jpeg?cs=srgb&dl=pexels-tanhatamannasyed-35652454.jpg&fm=jpg',
 'students':'https://images.pexels.com/photos/18265837/pexels-photo-18265837.jpeg?cs=srgb&dl=pexels-vantik93-18265837.jpg&fm=jpg',
 'award':'https://images.pexels.com/photos/38846534/pexels-photo-38846534.jpeg?cs=srgb&dl=pexels-ben-bouh-1812715675-38846534.jpg&fm=jpg',
}
# Home: swap only AI-looking illustrative image URLs. Existing school-documentation assets
# supplied in the project ZIP (including the two photos provided by the user) are preserved.
p=root/'index.html'; s=p.read_text()
# Ordered replacements based on the image blocks' unique current source URLs.
repls={
 'https://lh3.googleusercontent.com/aida-public/AB6AXuDU22SgUT7PhOV_oX-DV68qvu0X5CQUQugtgFXNVdl28TuQASi_5bckH4V6022MzuuVZAe_AwiQppCLoq1uLTRMkZ--mE_iWTeLz80cWA0y00vZcGSwJiBVyooByKEUWXRCdQXMZmPs0rEC4-sXwE1kyoErmgDEXAJyJtzOB2p1AVkHYftyFrMA6bFem7RhYG7N0hDPN5ivpeYCNgrDaEOtJcUdyEOHXYhl9-0x5lo':pexels['network'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuBipaXvvDEyHbVDbSXe00CWq0ElQ0ZLQYh_1uJ_jES6xXI4_6U-Iyph4HJF8RUp8fVczy9RxJpNuRMmED91cnYWVhcs5Kexo3GFmI22jW8XiDTSAiItQK9mGaT3AiLh6GX9UH-hgw4sLhkTEX_LDNpDr2jKSf9SlDyK38reGkCElnqenJkaPypGlTd34-ShmDYV1E4Yxe8cfdpEJXhbh-ZghU3vRaSklav8Z0mZYpU':pexels['cables'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuBtR3mRUgD-SBaXbG-LpCAjWw0_zpYz0xC0eH1azPVVS2HmGKMienDy4i3Fp4EiAi3sK-NG6AT0ozGmfsXe8kT-oqmIEwXEmhk4zSruf89fg4NAJt5x8sRXTn54Dcox0Zhg6UFLuOXHfKBx2twiH-ODH5Cr-t_dfk5KGL4dB5CndR4FieHzq-gbzKAZmDg9XNo85Wt4XVmDIBKpIRk29fGwt5vYtopUMMzhRYZmNz0':pexels['iot'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuCrz-X5SBnT_kyHn7v-Bt9jaTKdKI7IBZfL7eOAzKI7fIaYE1fI9877I2iBCg5zZ5OfYyH2rgMx1RzM779XbAJ9xXWh0wJwLKCAM2tuaMY1SBUTLwZqEfu4HJezUTC6Z86JclFZvfwHgDwYgw8avh0pbAPmWYic_km1kDJeimvSBkjpzIIOd-0QXzqaodGYxtO7cyTIZqzN1dA-42Fl4ukd2vYcaWqOWEABl39dbU0':pexels['network'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuDlOs6feDnprW04qrEUlKAH1bMCtt_B54eSMVGLJsid44xCeIgg8AmiJLqo_DIqiCzyvmiw3LZ6Nq09ZEJ1pUOPqYpERpFNooqHViDsPX-p3Sv8MbucJ4rmj7Pj5Kyo5YtM74JPSU73U3CbVpRRKAVaBtofEhFDvPgSaXJceq4XTed7gQKPnoD5pER06wHOSJWtRC-sAMaXDuB-aWmJ9WlJAkkeuIH9Cxpu6plkSp0':pexels['network'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuBI1EncXscwUs4osUWbB67ja7MHMeg9pb3KmdV3KcBo_jnDSpeF8xUgXRjH-BVSy8OgV_YwDOXJF8-GY42DBwSgFWBDLbB0BalajTRO8Og-ONYw5Dpl64saMDflDcWBAqqntvPv5zFvZ7ry6ttQ9k3l5dbaaCswK6JZGqHtoTzeN29fFhtzWE1ZvP0h2qJZQbtXaew7Kb4Jz52k0PFlSrOjUdfR-MFGdUTXaDRGaNw':pexels['network'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuDSzZK2vmJbfZnnkBROO0I7HXHVQc7wCIDmcQhLUo0S5sZQp-IeMd4ZdLH1kSvqQRMQ5uFId9vDgm58hmmL0YcNnMpsFMTrt56wY_SyR_3MZc1w8DU0kFy2qznyzVadK5lwouy2PpXhEu2W7m-U9QHvxBZzx9VFzqK9krwO5aeTIR3W6Iwyaa9hpdtsBd4fqbJySc2M_VaqQLHu4EU76PmB5yWW9Z59owyWfcJdOKo':pexels['iot'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuDSzZK2vmJbfZnnkBROO0I7HXHVQc7wCIDmcQhLUo0S5sZQp-IeMd4ZdLH1kSvqQRMQ5uFId9vDgm58hmmL0YcNnMpsFMTrt56wY_SyR_3MZc1w8DU0kFy2qznyzVadK5lwouy2PpXhEu2W7m-U9QHvxBZzx9VFzqK9krwO5aeTIR3W6Iwyaa9hpdtsBd4fqbJySc2M_VaqQLHu4EU76PmB5yWW9Z59owyWfcJdOKo':pexels['iot'],
 'https://lh3.googleusercontent.com/aida-public/AB6AXuA7gVPoBywfrfUU2bbwotLT-HznF_1_VikdFrvOynhSog8pjsxpmrolJgmYKjg6nLR44PRyLS0v0Ci3HmAgamUgWRgONKKCH1XFiV9DWEbNfzp2Ga1UOrhToDZW-834cSQmnPpHH54TygrlF5e-zIKIC3Noywyx5Vtnlgl9eJzK9k7Yss9b922jXfmL1y_2SgoPhGZZRV-sjiZby53f3TLRziC45CODj9sFFC0fx10':pexels['students'],
}
for old,new in repls.items(): s=s.replace(old,new)
# One AI alumni portrait is replaced with a neutral initials avatar (not a fake person's photo).
s=re.sub(r'<div class="bg-contain bg-no-repeat bg-center bg-center w-12 h-12 rounded-full bg-surface-container shrink-0" data-alt="Foto potret wajah Rian Pratama[^>]*></div>', '<div class="w-12 h-12 rounded-full bg-primary text-white flex items-center justify-center font-bold shrink-0" aria-label="Avatar inisial RP">RP</div>', s)
# Mark stock photos clearly so they are not mistaken for school documentation.
s=s.replace('Beberapa proyek yang berhasil dibangun dan diimplementasikan oleh siswa TKJ Muhi.', 'Beberapa proyek yang berhasil dibangun dan diimplementasikan oleh siswa TKJ Muhi. Foto stok pada sebagian kartu hanya ilustrasi, bukan dokumentasi kegiatan sekolah.')
s=s.replace('Foto candid kelompok siswa dan guru pembimbing jurusan TKJ SMK Muhammadiyah 1 Yogyakarta di dalam laboratorium jaringan komputer.', 'Foto ilustrasi siswa belajar di laboratorium komputer (foto stok Pexels), bukan dokumentasi TKJ Muhi.')
p.write_text(s)

# Replace generated/AI photos in curriculum, admissions and achievements pages.
# Keep institutional logos, maps and the user-provided school photos untouched.
p=root/'pendaftaran/index.html'; s=p.read_text(); s=re.sub(r'src="https://lh3.googleusercontent.com/aida-public/AB6AXuB5EJOuVETQsF-UG4JSnT06d3amCC9nb-MPiVyqVEmSivJ-Je2BSTwKPfu4H-ruEGRVVF0XnG7SPqIdbFHatikxxZdJoFeW7nLPxOcbna6L9GraEbMCQfJM_sSBR_6ngm8KpBEEcxr9zAlF0HnDi3GhjJNzVXfaPIMg5AzIsxIXZqW1Dr2dE3RGoi0m7VbRJ6uJ-O31qfhyd1miXNDjPOUxQpi7qmb_prpEx7l7OuU"', f'src="{pexels["students"]}"', s); p.write_text(s)

p=root/'kurikulum/index.html'; s=p.read_text()
# Replace only two instructional photos, not the school logo.
urls=re.findall(r'https://lh3\.googleusercontent\.com/aida-public/[^\"\']+', s)
for i,u in enumerate(urls):
    # use classroom photo for lab overview, network rack photo for server infrastructure
    s=s.replace(u, pexels['students'] if i==0 else pexels['network'], 1)
s=s.replace('Suasana Praktik Lab TKJ SMK Muhi', 'Foto ilustrasi praktik laboratorium komputer (foto stok Pexels)')
s=s.replace('Infrastruktur Server Lab TKJ', 'Foto ilustrasi perangkat jaringan dan server (foto stok Pexels)')
p.write_text(s)

p=root/'prestasi/index.html'; s=p.read_text()
# Main award image becomes a real stock graduation photo. Replace generated profile headshot with neutral initials.
s=re.sub(r'src="https://lh3.googleusercontent.com/aida-public/AB6AXuDVod80jsAcbx64L80ITHese9Wuhp2S2pqy-V74XQjRJsOxiIvVdnXGK3HTVuklgTctF4ODG1WlHeCgN178AfNf_8jURi6HrrkxrsL9-YXprei0OObRsBtsXKsYEnjMBkJ7AWMVTOYGs4oV_Bsq9aL-XwjVQW6HgiunX6RJnbvYzx2OBLgzFqIdDXvHYPKGWRNCz13yq5_iPHFvceGTAjqAyHfeaXhf8j0bJKh5-_k"', f'src="{pexels["award"]}"', s)
# Replace generated alumni image with an inline SVG initials avatar.
s=re.sub(r'<img class="w-10 h-10 rounded-full object-cover shrink-0" data-alt="Portrait of a confident young Indonesian male IT network engineer alumni[^>]*>', '<div class="w-10 h-10 rounded-full bg-primary text-white flex items-center justify-center font-bold shrink-0" aria-label="Avatar inisial alumni">RP</div>', s)
s=s.replace('A proud Indonesian vocational high school student in a crisp blue and white technical uniform holding a gleaming gold LKS trophy and certificate inside a modern computer networking laboratory', 'Foto ilustrasi wisuda dan pencapaian pendidikan dari Pexels; bukan dokumentasi prestasi siswa TKJ Muhi')
p.write_text(s)

# Add a source/usage note for transparent attribution and to distinguish stock images from school records.
(root/'SUMBER-FOTO-NON-AI.md').write_text('''# Sumber Foto Non-AI\n\nSebagian foto ilustrasi di situs menggunakan foto stok nyata (bukan gambar AI). Foto stok **bukan dokumentasi kegiatan atau prestasi TKJ Muhi**; gunakan dokumentasi sekolah asli jika tersedia untuk klaim kegiatan tertentu. Foto dokumentasi yang sebelumnya diberikan oleh pemilik situs tetap dipertahankan.\n\n## Sumber\n- Field Engineer, *Electronics Engineer Fixing Cables on Server* (Pexels): https://www.pexels.com/photo/electronics-engineer-fixing-cables-on-server-442150/\n- cottonbro studio, *Employee Working Through the Tangle of Cables Behind the Computer* (Pexels): https://www.pexels.com/photo/employee-working-through-the-tangle-of-cables-behind-the-computer-6804585/\n- Tanha Tamanna Syed, *Arduino Circuit Board with Tools on Workbench* (Pexels): https://www.pexels.com/photo/arduino-circuit-board-with-tools-on-workbench-35652454/\n- Михаил Крамор, *Students Studying in Computer Lab Setting* (Pexels): https://www.pexels.com/photo/students-studying-in-computer-lab-setting-18265837/\n- Ben Bouh, *Young Graduate with Trophy in Ceremony* (Pexels): https://www.pexels.com/photo/young-graduate-with-trophy-in-ceremony-38846534/\n\nPexels menandai halaman-halaman tersebut sebagai foto gratis / free to use. Periksa kembali ketentuan lisensi Pexels sebelum penggunaan atau distribusi lebih lanjut.\n''')
