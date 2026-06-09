string = ("0x5210 &#(@(!)__# 0x52do $<?>.'[[]'<>?? 0x5247 @$_%*_++)) 0x52dc halls**@}::'/, 0x5228 !@#cool*)* 0x52e8  #$%^&*(?>:&^%$# 0x5234 )(&*(^farts 0x52f4  QUIT?*%*:?>:<{%! 0x5240 *()*@#*#*) 0x5300  }<>:}#%&*)^%#&%% 0x524c BORAD ^)^$# 0x530c  <?:{}'(@(#(#_(#$( 0x524( )((&(&^*^^ 0x5318  tim:>?#%@!$!#$!@ 0x524@ *^#^!^&%@%@ 0x5319 $%@) FAlLOUT(*ADDS 0x525$ #^PAST^%%^ 0x5320 %^%HALO^*)84303- 0x528* @#%*(846%*) 0x5367 _^%$##$&*(())(&* 0x527! *&#HILL@!! 0x5389 )(*^$#@!$&*_^%%%")
string = string.split(" ")

#print(string)
g = []
for i in range(len(string)):
    if string[i] ==  " '', ":
        continue
    elif string[i] ==  "'',":
        continue
    else:
        g += [string[i]]
print(g)
password = "BORAD"
print("This is a guessing game look at the massive text the answer is in there.")
while True:

    userpassword = input("enter password ")
    up = userpassword
    if up != password:
        print("id incorrect")
    else:
        print("id accepted")
        break