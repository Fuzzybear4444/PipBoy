
# print(0x5210 &#(Tall_# 0x52do $<?>SAMSUNG?? 
#       0x5247 @MULLL)$#% 0x52dc halls**@}::'/, 
#       0x5228 !@#cool*)* 0x52e8  #$%KITTEN^%$# 
#       0x5234 )(&*(^farts 0x52f4  QUIT?*%*:?>:<{%!
#       0x5240 *MATRIX#*) 0x5300  }<>:}three)^%#&%%
#       0x524c BORAD^)^$# 0x530c  <?:{}'(@(#(#_(#$(
#       0x524( )((&(&^*^^ 0x5318  tim:>?#%@!$!#$!@
#       0x524@ *flags&%@%@ 0x5319 $%@)FAlLOUT(*ADDS
#       0x525$ #^PAST^%%^ 0x5320 %^%HALO^*)84303-
#       0x528* @#%*(846%*) 0x5367 _^%QUIT!$%*())(&*
#       0x527! *&#HILL@!! 0x5389 )(*^$#@!$&*_^%%%)

string = ("0x5210 &#(Tall_# 0x52do $<?>SAMSUNG?? 0x5247 @MULLL)$#% 0x52dc halls**@}::'/, 0x5228 !@#cool*)* 0x52e8  #$%KITTEN^%$#  0x5234 )(&*(^farts 0x52f4  QUIT?*%*:?>:<{%! 0x5240 *MATRIX#*) 0x5300  }<>:}three)^%#&%% 0x524c BORAD^)^$# 0x530c  <?:{}'(@(#(#_(#$( 0x524( )((&(&^*^^ 0x5318  tim:>?#%@!$!#$!@ 0x524@ *flags&%@%@ 0x5319 $%@)FAlLOUT(*ADDS 0x525$ #^PAST^%%^ 0x5320 %^%HALO^*)84303- 0x528* @#%*(846%*) 0x5367 _^%QUIT!$%*())(&* 0x527! *&#HILL@!! 0x5389 )(*^$#@!$&*_^%%%")
string = string.split(" ")

#print(string)
g = []
for i in range(len(string)):
    if string[i] == " '', ":
        continue
    else:
        g += [string[i]]
    

print(g)

password = "SAMSUNG"
print("This is a guessing game look at the massive text the answer is in there.\n")
while True:

    userpassword = input("Enter password: ")
    up = userpassword
    if up != password:
        print("ID incorrect")
    else:
        print("ID accepted")
        break