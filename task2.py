import json

with open("test.json","r") as f:
    data = json.load(f)

# avg budget of marketing active campaigns
total = 0
count = 0

for d in data["departments"]: #loop for all dept
    if d["name"] == "Marketing": #check only marketing dept
        for t in d["teams"]:
            if "campaigns" in t: 
                for c in t["campaigns"]:
                    if c["active"] == True: # for only active campaigns
                        total += c["budget"]
                        count += 1
#avg calculation
if count != 0:
    avg = total / count
else:
    avg = 0
print("Average active campaign budget:",avg)

# completed projects in engineering
done_proj = []

for d in data["departments"]: #check eng dept
    if d["name"] == "Engineering":
        for t in d["teams"]:
            if "projects" in t:
                for p in t["projects"]:
                    if p["completed"] == True:
                        done_proj.append(p["name"]) #add completed project

print("Completed Engineering projects:",done_proj)

# manager with max running work
mgr_count = {}

for d in data["departments"]:
    for t in d["teams"]:
        m = t["lead"]["name"]

        if m not in mgr_count: 
            mgr_count[m] = 0

        if "projects" in t: #count unfinished projectds
            for p in t["projects"]:
                if p["completed"] ==False:
                    mgr_count[m] += 1

        if "campaigns" in t: #count active high budget campaign
            for c in t["campaigns"]:
                if c["active"]== True and c["budget"] >= 50000:
                    mgr_count[m] += 1

top_mgr = max(mgr_count, key=mgr_count.get)
print("Manager with most running work:",top_mgr)

# projects with same team members
same_team={}
same_proj=[]

for d in data["departments"]:
    for t in d["teams"]:
        if "projects" in t:
            for p in t["projects"]:
                mem = sorted(p["team_members"])
                k = ",".join(mem)
                if k in same_team:
                    same_proj.append(same_team[k])
                    same_proj.append(p["name"])
                else:
                    same_team[k] = p["name"]

same_proj = list(set(same_proj))
print("Projects with same team members:",same_proj)
