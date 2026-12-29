from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Player, Score
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError

# Create your views here.

# its a post request in which we have to add players -- req body contains just a username
# what are the steps -- the url -- request body -- just reply with user is created
# url is configured in the config/urls now its navigates to view


# 1. get the user name via req.body
# 2. if its not valid like numbers or anything extra just throw the error
# 3. save the user name in the db by calling model we defined earlier
# 4. reply with -- user is created thats it
@csrf_exempt
def add_player(request):
    # request is arriving in the text --- we have to convert it into the? dictionary?
    data = request.body
    # data -- got the text from the request now it needs to convert into the dictionary -- json.loads() -- is the fn that convert text to dict 
    name = json.loads(data)['username'] #name is the whole dictionary now we just need the name key
    # now validate -- if name has something that not inculdes -- _ or letters or numbers -- anything elseee will discarded
    
    for char in name:
        if not char.isalnum() and char != "_":
            return JsonResponse({"error": "invalid username"}, status=400)
            
            

    # now call the model 
    # Player is the class -- username is its data -- we are giving something to it to save that data which is definedd in that class
    # soo i cann access that data via its instance
    # player = Player(name)
    # player.username
    player = Player(username=name)
    try:
        player.save() #save into db
        
    except IntegrityError:
        return JsonResponse({"message": "invalid username"})
    
    # assigning an instance of one class as the value of a relationship field in another class. -- this is called object association
    score = Score(player=player, points=0)
    score.save()
     
    # return the success message
    return JsonResponse({'message':'user is created'})



