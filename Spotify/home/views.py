from django.shortcuts import render,HttpResponse

# Create your views here.

def index(request):
    print("hello World")
    return HttpResponse('hello world')


def products(request):
    return HttpResponse("this is product page..")

from django.shortcuts import render,HttpResponse

# Create your views here.



from django.http import HttpResponse

def home(request):
    return HttpResponse("""
<style>
body{margin:0 padding:0 box-sizing:border-box background:#121212;color:white;font-family:Arial;width:100%;height:auto}
.card{transition:.3s}
.card:hover{transform:scale(1.08);box-shadow:0 20px 40px rgba(0,0,0,.6)}
.song{text-align:center;width:200px}
.song p{margin:10px 0 2px;font-weight:bold}
.song small{color:#aaa}
.song{cursor:pointer,transition:.2s,border-radius:10px,overflow:hidden,box-shadow:0 5px 15px rgba(0,0,0,.3),gap:20px}
.nav a{color:white;text-decoration:none;margin:0 12px;transition:.2s}
.nav a:hover{color:#1db954}






</style>

<body style='background:#121212;color:white;font-family:Arial;height:100vh'>

<div style='position:sticky;top:0;z-index:10;height:60px;background:#000;display:flex;align-items:center;justify-content:space-between;padding:0 30px'>
  <div style='color:#1db954;font-size:22px;font-weight:bold'>Spotify</div>
  <div class='nav'>
    <a>Premium</a><a>Support</a><a>Download</a><a>Profile</a>
    <button style='margin-left:15px;padding:8px 18px;border-radius:20px'>Log in</button>
  </div>
</div>

<div style='display:flex;gap:30px;flex-wrap:wrap'>
  <div style='width:260px;background:#000;padding:20px;height:calc(100vh - 60px)'>
    <p>Your Library</p>
    <button style='background:#1db954;border:none;padding:10px 20px;border-radius:20px'>+ Create Playlist</button>
  </div>

  <div style='flex:1;padding:20px;overflow:auto'>
    <input placeholder='What do you want to play?' style='padding:12px 20px;width:360px;border-radius:20px;border:none'>

    <h2>Trending songs</h2>
    <div style='display:flex;gap:20px;flex-wrap:wrap'>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/mN4BVrGxD_Y/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Oru Maalai</p>
        <small>Karthik</small>
      </div>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/FudfVyYWNxQ/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Saiyaara</p>
        <small>Tanishk Bagchi</small>
      </div>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/W38blZ4w820/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>En Kadhal Solla</p>
        <small>Yuvan Shankar Raja</small>
      </div>

      <div class='song'>
        <img class='card' src='https://tse1.mm.bing.net/th/id/OIP.polz03OpBR5REI5CA3B4DwHaEK' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Tune Jo Na Kaha</p>
        <small>Sohan Rahman ,MC Khan</small>
      </div>
    
      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/vFApE2KqMU0/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Mehrama</p>
        <small>Darshan Raval</small>
      </div>

    </div>

    <h2 style='margin-top:30px'>Popular artists</h2>
    <div style='display:flex;gap:25px;flex-wrap:wrap'>

      <div class='song'>
        <img class='card' src='https://cdn.dnaindia.com/sites/default/files/styles/full/public/2020/12/18/944296-armaanmalik.jpg' width='140' height='140' style='border-radius:50%'>
        <p>Armaan Malik</p>
        <small>Artist</small>
      </div>

      <div class='song'>
        <img class='card' src='https://media.ipassio.com/media/ckeditor_image/2023/08/16/shreya-ghoshal-facebook.webp' width='140' height='140' style='border-radius:50%'>
        <p>Shreya Ghoshal</p>
        <small>Artist</small>
      </div>
      <div class='song'>
        <img class='card' src='https://th.bing.com/th/id/R.6851cdf7d43bb17bcbd9040adfad2e9e?rik=J9fCWwIzm6Q7kA&riu=http%3a%2f%2fimage3.mouthshut.com%2fimages%2fimagesp%2f925733114s.jpg&ehk=EV7bcopbRSjntiaIryb9btbY4c7siJdmIcATqvALiSo%3d&risl=&pid=ImgRaw&r=0' width='140' height='140' style='border-radius:50%'>
        <p>Arjith Singh</p>
        <small>Artist</small>
      </div>
      <div class='song'>
        <img class='card' src='https://th.bing.com/th/id/R.3d757f9d6fdc9ed767ab1f032862d404?rik=q7tRclP6CyXRKQ&riu=http%3a%2f%2fin.bmscdn.com%2fiedb%2fartist%2fimages%2fwebsite%2fposter%2flarge%2fneha-kakkar-1050267-14-09-2017-01-20-07.jpg&ehk=w6lV9wLSF4f3jKTh3eEZ8gtc42dReb4NZ6tMYbar%2bhA%3d&risl=&pid=ImgRaw&r=0' width='140' height='140' style='border-radius:50%'>
        <p>Neha Kakkar</p>
        <small>Artist</small>
      </div>
                        
      <div class='song'>
        <img class='card' src='https://tse1.mm.bing.net/th/id/OIP.-2Omg86mSdUnNCeOAgMiVAHaII?w=800&h=878&rs=1&pid=ImgDetMain&o=7&rm=3' width='140' height='140' style='border-radius:50%'>
        <p>Sid Sriram</p>
        <small>Artist</small>
      </div>

    </div>
                        
    
     <h2 style='margin-top:50px'>Popular albums and Singles</h2>
    <div style='display:flex;gap:20px;flex-wrap:wrap'>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/mN4BVrGxD_Y/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Oru Maalai</p>
        <small>Karthik</small>
      </div>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/FudfVyYWNxQ/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Saiyaara</p>
        <small>Tanishk Bagchi</small>
      </div>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/W38blZ4w820/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>En Kadhal Solla</p>
        <small>Yuvan Shankar Raja</small>
      </div>

      <div class='song'>
        <img class='card' src='https://i.ytimg.com/vi/H1YR5rsScC8/maxresdefault.jpg' width='200' height='180' style='border-radius:10px;margin:20px; '>
        <p>Janiye</p>
        <small>Shankar Mahadevan,Neha Rajpa</small>
      </div>
<div class="song">
  <img class="card" src="https://lyricalsansar.com/wp-content/uploads/2022/01/Tum-Hi-Ho-Lyrics.jpg" width="220" height="180" style='border-radius:10px;margin:20px;>
  <p>Tum Hi Ho</p>
  <small>Arijit Singh</small>
</div>
<div class="song">
  <img class="card" src="https://lyricalsansar.com/wp-content/uploads/2022/01/Tum-Hi-Ho-Lyrics.jpg" width="220" height="180" style='border-radius:10px;margin:20px;>
  <p>Tum Hi Ho</p>
  <small>Arijit Singh</small>
</div>


    </div>
<footer style='margin-top:50px;padding:20px;text-align:center'>
  <a>Legal</a><a>Privacy Center |</a><a>Privacy Policy |</a><a>Cookies |</a><a>About Ads</a>
  <p style='color:#aaa;margin-top:15px'>&copy; 2024 Spotify AB</p>  
                        


  </div>
</div>

</body>
""")