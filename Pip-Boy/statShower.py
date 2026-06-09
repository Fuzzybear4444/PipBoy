import random


def stats():
    roll = False
    Health_stats = "it's not looking too good"
    Health_stats_2 ="you should probably hit the gym my friend"
    Health_stats_3 ="like a healthy baby boy good job"
    Health_stats_4 ="you're ok"
    charisma_stats = "might need some plastic surgery"
    charisma_stats_2 ="definitely need plastic surgery my god"
    charisma_stats_3 ="your looking good"
    charisma_stats_4 ="you could get away with things like caillou"
    luck_stats = "flipped a coin now you have cancer good job"
    luck_stats_2 ="you just won 1 million dollars (in nickles)"
    luck_stats_3 ="you were the 100th customer in a new store opening (free food)"
    luck_stats_4 ="winning lottery and hitting jackpots just cause you can"
    smarts_stats = "he, he, crayons"
    smarts_stats_2="you only need a guide sometimes for puzzles"
    smarts_stats_3="you're the one that makes the guides for puzzles"
    smarts_stats_4="smarter than Einstein nice"
    if roll == False:
        x = random.randint(1,4)
        roll = True
    if x == 1:
        health_rand = Health_stats
    elif x == 2:
        health_rand = Health_stats_2
    elif x == 3:
        health_rand = Health_stats_3
    else:
        health_rand = Health_stats_4
    c = random.randint(1,4)
    if c == 1:
        charisma_rand = charisma_stats
    elif c ==2:
        charisma_rand = charisma_stats_2
    elif c == 3:
        charisma_rand = charisma_stats_3
    else:
        charisma_rand = charisma_stats_4
    l = random.randint(1,4)
    if l == 1:
        luck_rand = luck_stats
    elif l == 2:
        luck_rand =luck_stats_2
    elif l == 3:
        luck_rand = luck_stats_3
    else:
        luck_rand = luck_stats_4
    s = random.randint(1,4)
    if s ==1:
        smarts_rand = smarts_stats
    elif s == 2:
        smarts_rand = smarts_stats_2
    elif s ==3:
        smarts_rand = smarts_stats_3
    else:
        smarts_rand = smarts_stats_4

    print('STATS')
    print('Health:',health_rand)
    print('Charisma:',charisma_rand)
    print('luck:',luck_rand)
    print('intelligence:',smarts_rand)