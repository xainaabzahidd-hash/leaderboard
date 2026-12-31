from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Player, Score
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError, transaction
from django.views.decorators.http import require_GET, require_POST


# 1. get the user name via req.body
# 2. if its not valid like numbers or anything extra just throw the error
# 3. save the user name in the db by calling model we defined earlier
# 4. reply with -- user is created thats it


@csrf_exempt
@require_POST
def add_player(request):
    # request is arriving in the text --- we have to convert it into the? dictionary?
    try:
        data = request.body     # data -- got the text from the request now it needs to convert into the dictionary -- json.loads() -- is the fn that convert text to dict 
        name = json.loads(data)['username'] #name is the whole dictionary now we just need the name key   # now validate -- if name has something that not inculdes -- _ or letters or numbers -- anything elseee will discarded
    except(ValueError, KeyError, TypeError):
        return JsonResponse({"error": "send json with the username"}, status=400)
    
    # by sending the request again its giving 200 response
    if not isinstance (name, str) or not name.strip():
        return JsonResponse({"error": "name must be a non-empty string"}, status=400)
    
    for char in name:
        if not char.isalnum() and char != "_":
            return JsonResponse({"error": "invalid username"}, status=400)
            
            
    # Player is the class -- username is its data -- we are giving something to it to save that data which is definedd in that class
    # soo i cann access that data via its instance
    # player = Player(name)
    # player.username
    player = Player(username=name)
    try:
        player.save() #save into db
        
    except IntegrityError:
        return JsonResponse({"message": "invalid username"}, status=400)
    
    score = Score(player=player, points=0) # assigning an instance of one class as the value of a relationship field in another class. -- this is called object association
    score.save()
     
    # return the success message
    return JsonResponse({'message':'user is created'})


@csrf_exempt
@require_GET

# get points via username
def get_points(request):
    # get the user name from query params
    username = request.GET.get('username')
    
    if not username:
        return JsonResponse({'error': "username is required"}, status=400)
    
    try:
        player = Player.objects.get(username=username)
        score = Score.objects.get(player=player)
        
    except:
        return JsonResponse({"error": "player not found"}, status=404)
        
    return JsonResponse({"username": username, "points": score.points  })



@csrf_exempt
@require_POST

def add_points(request):
    # request has two things one in query param(username) the other is in the body -- points can be addedd against the player -- fetch the player then fetch its points -- then add the points to it like addition
    playername = request.GET.get("username") # get it through the query params
    player_points = json.loads(request.body).get("points")
    
    player_name_db = Player.objects.get(username=playername)
    score = Score.objects.get(player=player_name_db)
    
    score.points = player_points + score.points
    score.save()
    
    
    return JsonResponse({"message": "player is created", "player name": player_name_db, "points": score.points})



from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Player, Score
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError, transaction
from django.views.decorators.http import require_GET, require_POST


# 1. get the user name via req.body
# 2. if its not valid like numbers or anything extra just throw the error
# 3. save the user name in the db by calling model we defined earlier
# 4. reply with -- user is created thats it


@csrf_exempt
@require_POST
def add_player(request):
    # request is arriving in the text --- we have to convert it into the? dictionary?
    try:
        data = request.body     # data -- got the text from the request now it needs to convert into the dictionary -- json.loads() -- is the fn that convert text to dict 
        name = json.loads(data)['username'] #name is the whole dictionary now we just need the name key   # now validate -- if name has something that not inculdes -- _ or letters or numbers -- anything elseee will discarded
    except(ValueError, KeyError, TypeError):
        return JsonResponse({"error": "send json with the username"}, status=400)
    
    # by sending the request again its giving 200 response
    if not isinstance (name, str) or not name.strip():
        return JsonResponse({"error": "name must be a non-empty string"}, status=400)
    
    for char in name:
        if not char.isalnum() and char != "_":
            return JsonResponse({"error": "invalid username"}, status=400)
            
            
    # Player is the class -- username is its data -- we are giving something to it to save that data which is definedd in that class
    # soo i cann access that data via its instance
    # player = Player(name)
    # player.username
    player = Player(username=name)
    try:
        player.save() #save into db
        
    except IntegrityError:
        return JsonResponse({"message": "invalid username"}, status=400)
    
    score = Score(player=player, points=0) # assigning an instance of one class as the value of a relationship field in another class. -- this is called object association
    score.save()
     
    # return the success message
    return JsonResponse({'message':'user is created'})


@csrf_exempt
@require_GET

# get points via username
def get_points(request):
    # get the user name from query params
    username = request.GET.get('username')
    
    if not username:
        return JsonResponse({'error': "username is required"}, status=400)
    
    try:
        player = Player.objects.get(username=username)
        score = Score.objects.get(player=player)
        
    except:
        return JsonResponse({"error": "player not found"}, status=404)
        
    return JsonResponse({"username": username, "points": score.points  })


@csrf_exempt
@require_POST

def add_points(request):
    # request has two things one in query param(username) the other is in the body -- points can be addedd against the player -- fetch the player then fetch its points -- then add the points to it like addition
    playername = request.GET.get("username") # get it through the query params
    player_points = json.loads(request.body).get("points")
    
    if(playername is None ):
        return JsonResponse({"message": "player is missing"}, status=400)
    
    if(player_points is None or isinstance(player_points,str) ):
        return JsonResponse({"message": "points must be a valid number"})
    
    if(player_points < 0):
        return JsonResponse({"message": "points must be greater then or equal to 0"})
    
    
    player_obj = Player.objects.get(username=playername) #player_obj is the db object

    score = Score.objects.get(player=player_obj)
    
    score.points = player_points + score.points
    score.save()
    
    
    return JsonResponse({"message": "player is created", "player name": player_obj.username, "points": score.points})


@csrf_exempt
@require_GET
# get all players
def get_players(request):
    if not request.GET or not request.body:
        players=list(Player.objects.all().values())
        print("players in db=====================", players)

        return JsonResponse({"message": "players retrieved successfully", "players": players}, status=200)
    
    return JsonResponse({"error": "no parameters or body allowed"}, status=400)





# get player, get players 
 
def get_leaderboard():
    print("hello leaderboard")
    
    
    
    
def get_player_rank():
    print("player rankk")