for i in range(101):   # change 100 to exact count of @
    print("@", end="")
print()
# Row 2
for i in range(101):
    print("@", end="")
print()
# Row 3
for i in range(101):  # total characters in the row
    if i == 36:          # position of first %
        print("%", end="")
    elif i in [47, 48, 49]:   # positions of %%%
        print("%", end="")
    elif i in [53, 54]:       # positions of %%
        print("%", end="")
    else:
        print("@", end="")

print()
# Row 4
for i in range(101):

    # First block: %%%%%%
    if i in range(29, 35):        # positions 29–34
        print("%", end="")

    # Second block: %%%
    elif i in range(36, 39):      # positions 36–38
        print("%", end="")

    # Middle pattern: % # %
    elif i == 47 or i == 49:      # % symbols
        print("%", end="")
    elif i == 48:                 # # symbol
        print("#", end="")

    # Block: %%%%
    elif i in range(57, 61):      # positions 57–60
        print("%", end="")

    # Everything else is @
    else:
        print("@", end="")

print()
# Row 5
for i in range(101):

    # Block 1: %%%%%%
    if i in range(29, 35):          # positions 29–34
        print("%", end="")

    # Single #
    elif i == 35:
        print("#", end="")

    # Block 2: %%%%%
    elif i in range(36, 41):        # positions 36–40
        print("%", end="")

    # Block 3: %%%%
    elif i in range(47, 51):        # positions 47–50
        print("%", end="")

    # Block 4: ##%
    elif i == 51 or i == 52:        # ##
        print("#", end="")
    elif i == 53:                   # %
        print("%", end="")

    # Block 5: %%
    elif i in range(58, 60):        # positions 58–59
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 6
for i in range(101):

    # % symbols positions (manually found)
    if i in [28, 29]:                 # %%
        print("%", end="")

    elif i == 31:                     # %
        print("%", end="")
    elif i == 33:                     # %
        print("%", end="")

    elif i in [37, 38]:               # %%
        print("%", end="")

    elif i == 46:                     # %
        print("%", end="")

    elif i in [49, 50]:               # %%
        print("%", end="")

    elif i in [53, 54]:               # %%
        print("%", end="")

    elif i in [61, 62, 63]:           # %%%
        print("%", end="")

    elif i == 66:                     # %
        print("%", end="")

    else:
        print("@", end="")

print()
# Row 7
for i in range(101):

    # First %% block
    if i in [33, 34]:
        print("%", end="")

    # Single % after some @@@@
    elif i == 44:
        print("%", end="")

    # Another single %
    elif i == 48:
        print("%", end="")

    # Another single %
    elif i == 58:
        print("%", end="")

    # Block %%#%%
    elif i in [64, 65]:
        print("%", end="")

    elif i == 66:
        print("#", end="")

    elif i in [67, 68]:
        print("%", end="")

    # Remaining are @
    else:
        print("@", end="")

print()
# Row 8
for i in range(101):

    # Single %
    if i == 30:
        print("%", end="")

    # Block %%
    elif i in [33, 34]:
        print("%", end="")

    # Block %%
    elif i in [45, 46]:
        print("%", end="")

    # Block %%
    elif i in [49, 50]:
        print("%", end="")

    # Block ## 
    elif i in [51, 52]:
        print("#", end="")

    # Block %%
    elif i in [53, 54]:
        print("%", end="")

    # Block %%%%%%
    elif i in range(56, 62):
        print("%", end="")

    # % # %%
    elif i == 63:
        print("%", end="")
    elif i == 64:
        print("#", end="")
    elif i in [65, 66]:
        print("%", end="")

    # Single %
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 9
for i in range(101):

    # Starting %%
    if i in [30, 31]:
        print("%", end="")

    # % # %%
    elif i == 33:
        print("%", end="")
    elif i == 34:
        print("#", end="")
    elif i in [35, 36]:
        print("%", end="")

    # Block %%
    elif i in [44, 45]:
        print("%", end="")

    # Block %%
    elif i in [49, 50]:
        print("%", end="")

    # Block %%
    elif i in [54, 55]:
        print("%", end="")

    # Block %%%%
    elif i in range(57, 61):
        print("%", end="")

    # Block %%%%%
    elif i in range(66, 71):
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 10
for i in range(101):

    # Block %%%%%
    if i in range(29, 34):
        print("%", end="")

    # Single #
    elif i == 34:
        print("#", end="")

    # Block %%%%
    elif i in range(35, 39):
        print("%", end="")

    # Single %
    elif i == 45:
        print("%", end="")

    # Block %%
    elif i in [55, 56]:
        print("%", end="")

    # Single %
    elif i == 59:
        print("%", end="")

    # Ending %%
    elif i in [66, 67]:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 11
for i in range(101):

    # %@@%%%##%%@@%%@@@@@@@%#%@@%%%%%#%@@@%
    if i == 32:
        print("%", end="")

    elif i in [34, 35, 36]:
        print("%", end="")

    elif i in [37, 38]:
        print("#", end="")

    elif i in [39, 40]:
        print("%", end="")

    elif i in [43, 44]:
        print("%", end="")

    elif i == 53:
        print("%", end="")

    elif i == 54:
        print("#", end="")

    elif i == 55:
        print("%", end="")

    elif i in [58, 59, 60, 61, 62]:
        print("%", end="")

    elif i == 63:
        print("#", end="")

    elif i == 64:
        print("%", end="")

    elif i == 68:
        print("%", end="")

    else:
        print("@", end="")

print()
# Row 12
for i in range(101):

    # Special symbols positions

    # % # * #
    if i == 34:
        print("%", end="")
    elif i == 35:
        print("#", end="")
    elif i == 36:
        print("*", end="")
    elif i == 37:
        print("#", end="")

    # %% 
    elif i in [38, 39]:
        print("%", end="")

    # # 
    elif i == 40:
        print("#", end="")

    # % 
    elif i == 41:
        print("%", end="")

    # @%%%
    elif i in [43, 44]:
        print("%", end="")

    elif i == 46:
        print("%", end="")

    # @%% 
    elif i in [48, 49]:
        print("%", end="")

    # ## block
    elif i in [56, 57]:
        print("#", end="")

    # %% block
    elif i in [65, 66]:
        print("%", end="")

    # # symbol
    elif i == 69:
        print("#", end="")

    # %%% block
    elif i in [70, 71, 72]:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 13
for i in range(101):

    # #### block
    if i in [30, 31, 32, 33]:
        print("#", end="")

    # +
    elif i == 34:
        print("+", end="")

    # *
    elif i == 35:
        print("*", end="")

    # %
    elif i == 36:
        print("%", end="")

    # #
    elif i == 37:
        print("#", end="")

    # *
    elif i == 38:
        print("*", end="")

    # ###### block
    elif i in range(39, 45):
        print("#", end="")

    # ** block
    elif i in [45, 46]:
        print("*", end="")

    # ### block
    elif i in [47, 48, 49]:
        print("#", end="")

    # %%%%% block
    elif i in range(50, 55):
        print("%", end="")

    # #
    elif i == 55:
        print("#", end="")

    # %
    elif i == 56:
        print("%", end="")

    # @@%%
    elif i in [58, 59]:
        print("%", end="")

    # #
    elif i == 60:
        print("#", end="")

    # %%
    elif i in [61, 62]:
        print("%", end="")

    # %%% at end
    elif i in [66, 67, 68]:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 14
for i in range(101):

    # %
    if i == 28:
        print("%", end="")

    # ##
    elif i in [29, 30]:
        print("#", end="")

    # +
    elif i == 31:
        print("+", end="")

    # **
    elif i in [32, 33]:
        print("*", end="")

    # #
    elif i == 34:
        print("#", end="")

    # *
    elif i == 35:
        print("*", end="")

    # ----
    elif i in [36, 37, 38, 39]:
        print("-", end="")

    # ==
    elif i in [40, 41]:
        print("=", end="")

    # +
    elif i == 42:
        print("+", end="")

    # =
    elif i == 43:
        print("=", end="")

    # ++++++
    elif i in range(44, 50):
        print("+", end="")

    # *
    elif i == 50:
        print("*", end="")

    # ##
    elif i in [51, 52]:
        print("#", end="")

    # %%%%
    elif i in range(53, 57):
        print("%", end="")

    # #
    elif i == 57:
        print("#", end="")

    # ++
    elif i in [58, 59]:
        print("+", end="")

    # *
    elif i == 60:
        print("*", end="")

    # ##
    elif i in [61, 62]:
        print("#", end="")

    # %%%%
    elif i in range(63, 67):
        print("%", end="")

    # #
    elif i == 67:
        print("#", end="")

    # %
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 15
for i in range(101):

    # # at start
    if i == 28:
        print("#", end="")

    # *
    elif i == 29:
        print("*", end="")

    # ++
    elif i in [30, 31]:
        print("+", end="")

    # ==
    elif i in [32, 33]:
        print("=", end="")

    # ----------
    elif i in range(34, 44):
        print("-", end="")

    # ==
    elif i in [44, 45]:
        print("=", end="")

    # ---
    elif i in [46, 47, 48]:
        print("-", end="")

    # =
    elif i == 49:
        print("=", end="")

    # #
    elif i == 50:
        print("#", end="")

    # ***
    elif i in [51, 52, 53]:
        print("*", end="")

    # %
    elif i == 54:
        print("%", end="")

    # @
    elif i == 55:
        print("@", end="")

    # +
    elif i == 56:
        print("+", end="")

    # =
    elif i == 57:
        print("=", end="")

    # +++
    elif i in [58, 59, 60]:
        print("+", end="")

    # ##
    elif i in [61, 62]:
        print("#", end="")

    # %%%%%
    elif i in range(63, 68):
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 16
for i in range(101):

    # %
    if i == 27:
        print("%", end="")

    # #
    elif i == 28:
        print("#", end="")

    # +
    elif i == 29:
        print("+", end="")

    # ==
    elif i in [30, 31]:
        print("=", end="")

    # ---------
    elif i in range(32, 41):
        print("-", end="")

    # ::::::::::
    elif i in range(41, 51):
        print(":", end="")

    # =
    elif i == 51:
        print("=", end="")

    # *
    elif i == 52:
        print("*", end="")

    # %
    elif i == 53:
        print("%", end="")

    # *
    elif i == 54:
        print("*", end="")

    # -
    elif i == 55:
        print("-", end="")

    # ==
    elif i in [56, 57]:
        print("=", end="")

    # ++++
    elif i in [58, 59, 60, 61]:
        print("+", end="")

    # *
    elif i == 62:
        print("*", end="")

    # #
    elif i == 63:
        print("#", end="")

    # *
    elif i == 64:
        print("*", end="")

    # %
    elif i == 65:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 17
for i in range(101):

    # %%%
    if i in [24, 25, 26]:
        print("%", end="")

    # #
    elif i == 27:
        print("#", end="")

    # *
    elif i == 28:
        print("*", end="")

    # +
    elif i == 29:
        print("+", end="")

    # =
    elif i == 30:
        print("=", end="")

    # --------
    elif i in range(31, 39):
        print("-", end="")

    # :::::::::::::::::::::
    elif i in range(39, 57):
        print(":", end="")

    # --
    elif i in [57, 58]:
        print("-", end="")

    # ==
    elif i in [59, 60]:
        print("=", end="")

    # +
    elif i == 61:
        print("+", end="")

    # =
    elif i == 62:
        print("=", end="")

    # +
    elif i == 63:
        print("+", end="")

    # #
    elif i == 64:
        print("#", end="")

    # %
    elif i == 65:
        print("%", end="")

    # #
    elif i == 66:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 18
for i in range(101):

    # %%
    if i in [23, 24]:
        print("%", end="")

    # ##
    elif i in [25, 26]:
        print("#", end="")

    # *
    elif i == 27:
        print("*", end="")

    # +
    elif i == 28:
        print("+", end="")

    # =
    elif i == 29:
        print("=", end="")

    # -------
    elif i in range(30, 37):
        print("-", end="")

    # ::::::
    elif i in range(37, 43):
        print(":", end="")

    # .
    elif i == 43:
        print(".", end="")

    # :::::::::::::::::::
    elif i in range(44, 59):
        print(":", end="")

    # --
    elif i in [59, 60]:
        print("-", end="")

    # =
    elif i == 61:
        print("=", end="")

    # **
    elif i in [62, 63]:
        print("*", end="")

    # ++
    elif i in [64, 65]:
        print("+", end="")

    # *
    elif i == 66:
        print("*", end="")

    # #
    elif i == 67:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 19
for i in range(101):

    # %
    if i == 23:
        print("%", end="")

    # ##
    elif i in [24, 25]:
        print("#", end="")

    # **
    elif i in [26, 27]:
        print("*", end="")

    # =
    elif i == 28:
        print("=", end="")

    # ------
    elif i in range(29, 35):
        print("-", end="")

    # :
    elif i == 35:
        print(":", end="")

    # --
    elif i in [36, 37]:
        print("-", end="")

    # ::::::
    elif i in range(38, 43):
        print(":", end="")

    # .......
    elif i in range(43, 50):
        print(".", end="")

    # ::::
    elif i in range(50, 54):
        print(":", end="")

    # .
    elif i == 54:
        print(".", end="")

    # ::::
    elif i in range(55, 59):
        print(":", end="")

    # ---
    elif i in [59, 60, 61]:
        print("-", end="")

    # ==
    elif i in [62, 63]:
        print("=", end="")

    # +++
    elif i in [64, 65, 66]:
        print("+", end="")

    # *
    elif i == 67:
        print("*", end="")

    # %
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 20
for i in range(101):

    # %
    if i == 23:
        print("%", end="")

    # ***
    elif i in [24, 25, 26]:
        print("*", end="")

    # +
    elif i == 27:
        print("+", end="")

    # ==
    elif i in [28, 29]:
        print("=", end="")

    # -
    elif i == 30:
        print("-", end="")

    # ========
    elif i in range(31, 39):
        print("=", end="")

    # +
    elif i == 39:
        print("+", end="")

    # *
    elif i == 40:
        print("*", end="")

    # +++
    elif i in [41, 42, 43]:
        print("+", end="")

    # --
    elif i in [44, 45]:
        print("-", end="")

    # :
    elif i == 46:
        print(":", end="")

    # .......
    elif i in range(47, 54):
        print(".", end="")

    # :::::::
    elif i in range(54, 61):
        print(":", end="")

    # --
    elif i in [61, 62]:
        print("-", end="")

    # =
    elif i == 63:
        print("=", end="")

    # +++
    elif i in [64, 65, 66]:
        print("+", end="")

    # *
    elif i == 67:
        print("*", end="")

    # %
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 21
for i in range(101):

    # %
    if i == 23:
        print("%", end="")

    # ***
    elif i in [24, 25, 26]:
        print("*", end="")

    # +
    elif i == 27:
        print("+", end="")

    # =
    elif i == 28:
        print("=", end="")

    # --
    elif i in [29, 30]:
        print("-", end="")

    # ==
    elif i in [31, 32]:
        print("=", end="")

    # ---
    elif i in [33, 34, 35]:
        print("-", end="")

    # :::
    elif i in [36, 37, 38]:
        print(":", end="")

    # ---
    elif i in [39, 40, 41]:
        print("-", end="")

    # ::::::
    elif i in range(42, 48):
        print(":", end="")

    # ..
    elif i in [48, 49]:
        print(".", end="")

    # ::::
    elif i in range(50, 54):
        print(":", end="")

    # --
    elif i in [54, 55]:
        print("-", end="")

    # ++
    elif i in [56, 57]:
        print("+", end="")

    # **
    elif i in [58, 59]:
        print("*", end="")

    # ====
    elif i in [60, 61, 62, 63]:
        print("=", end="")

    # +++
    elif i in [64, 65, 66]:
        print("+", end="")

    # #
    elif i == 67:
        print("#", end="")

    # %
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 22
for i in range(101):

    # #
    if i == 24:
        print("#", end="")

    # +
    elif i == 25:
        print("+", end="")

    # *
    elif i == 26:
        print("*", end="")

    # +
    elif i == 27:
        print("+", end="")

    # ---
    elif i in [28, 29, 30]:
        print("-", end="")

    # +
    elif i == 31:
        print("+", end="")

    # **
    elif i in [32, 33]:
        print("*", end="")

    # ###
    elif i in [34, 35, 36]:
        print("#", end="")

    # *****
    elif i in range(37, 42):
        print("*", end="")

    # +
    elif i == 42:
        print("+", end="")

    # =
    elif i == 43:
        print("=", end="")

    # -
    elif i == 44:
        print("-", end="")

    # ::::
    elif i in range(45, 49):
        print(":", end="")

    # .
    elif i == 49:
        print(".", end="")

    # :::
    elif i in range(50, 53):
        print(":", end="")

    # ----
    elif i in range(53, 57):
        print("-", end="")

    # ==
    elif i in [57, 58]:
        print("=", end="")

    # +++++
    elif i in range(59, 64):
        print("+", end="")

    # ***
    elif i in [64, 65, 66]:
        print("*", end="")

    # #
    elif i == 67:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 23
for i in range(101):

    # #
    if i == 19:
        print("#", end="")

    # %
    elif i == 20:
        print("%", end="")

    # # 
    elif i == 23:
        print("#", end="")

    # +
    elif i == 24:
        print("+", end="")

    # ##
    elif i in [25, 26]:
        print("#", end="")

    # +
    elif i == 27:
        print("+", end="")

    # -
    elif i == 28:
        print("-", end="")

    # =
    elif i == 29:
        print("=", end="")

    # -
    elif i == 30:
        print("-", end="")

    # *
    elif i == 31:
        print("*", end="")

    # %%%%
    elif i in range(32, 36):
        print("%", end="")

    # #
    elif i == 36:
        print("#", end="")

    # %%%%%
    elif i in range(37, 42):
        print("%", end="")

    # #
    elif i == 42:
        print("#", end="")

    # **
    elif i in [43, 44]:
        print("*", end="")

    # +
    elif i == 45:
        print("+", end="")

    # -
    elif i == 46:
        print("-", end="")

    # :::
    elif i in [47, 48, 49]:
        print(":", end="")

    # ---
    elif i in [50, 51, 52]:
        print("-", end="")

    # ==
    elif i in [53, 54]:
        print("=", end="")

    # ++++++++
    elif i in range(55, 63):
        print("+", end="")

    # *
    elif i == 63:
        print("*", end="")

    # #
    elif i == 64:
        print("#", end="")

    # *
    elif i == 65:
        print("*", end="")

    # #
    elif i == 66:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 24
for i in range(101):

    # *
    if i == 18:
        print("*", end="")

    # --
    elif i in [19, 20]:
        print("-", end="")

    # ::
    elif i in [21, 22]:
        print(":", end="")

    # -
    elif i == 23:
        print("-", end="")

    # ==
    elif i in [24, 25]:
        print("=", end="")

    # +
    elif i == 26:
        print("+", end="")

    # =
    elif i == 27:
        print("=", end="")

    # -
    elif i == 28:
        print("-", end="")

    # :
    elif i == 29:
        print(":", end="")

    # =
    elif i == 30:
        print("=", end="")

    # +
    elif i == 31:
        print("+", end="")

    # #
    elif i == 32:
        print("#", end="")

    # %%%%
    elif i in range(33, 37):
        print("%", end="")

    # #######
    elif i in range(37, 44):
        print("#", end="")

    # ***
    elif i in [44, 45, 46]:
        print("*", end="")

    # +
    elif i == 47:
        print("+", end="")

    # -
    elif i == 48:
        print("-", end="")

    # :
    elif i == 49:
        print(":", end="")

    # -
    elif i == 50:
        print("-", end="")

    # +
    elif i == 51:
        print("+", end="")

    # **
    elif i in [52, 53]:
        print("*", end="")

    # +
    elif i == 54:
        print("+", end="")

    # #
    elif i == 55:
        print("#", end="")

    # %%%%%%%%%%%
    elif i in range(56, 67):
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 25
for i in range(101):

    # =
    if i == 18:
        print("=", end="")

    # ::::
    elif i in range(19, 23):
        print(":", end="")

    # ..
    elif i in [23, 24]:
        print(".", end="")

    # -
    elif i == 25:
        print("-", end="")

    # +
    elif i == 26:
        print("+", end="")

    # ---
    elif i in [27, 28, 29]:
        print("-", end="")

    # =
    elif i == 30:
        print("=", end="")

    # *
    elif i == 31:
        print("*", end="")

    # #############
    elif i in range(32, 45):
        print("#", end="")

    # *
    elif i == 45:
        print("*", end="")

    # +
    elif i == 46:
        print("+", end="")

    # -
    elif i == 47:
        print("-", end="")

    # :::
    elif i in [48, 49, 50]:
        print(":", end="")

    # =
    elif i == 51:
        print("=", end="")

    # +
    elif i == 52:
        print("+", end="")

    # **
    elif i in [53, 54]:
        print("*", end="")

    # ##
    elif i in [55, 56]:
        print("#", end="")

    # %%
    elif i in [57, 58]:
        print("%", end="")

    # @
    elif i == 59:
        print("@", end="")

    # #
    elif i == 60:
        print("#", end="")

    # %
    elif i == 61:
        print("%", end="")

    # @@
    elif i in [62, 63]:
        print("@", end="")

    # %%%
    elif i in [64, 65, 66]:
        print("%", end="")

    # #
    elif i == 67:
        print("#", end="")

    # *
    elif i == 68:
        print("*", end="")

    # ##
    elif i in [69, 70]:
        print("#", end="")

    # %
    elif i == 71:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 26
for i in range(101):

    # =
    if i == 18:
        print("=", end="")

    # ::
    elif i in [19, 20]:
        print(":", end="")

    # -
    elif i == 21:
        print("-", end="")

    # :::
    elif i in [22, 23, 24]:
        print(":", end="")

    # +
    elif i == 25:
        print("+", end="")

    # =
    elif i == 26:
        print("=", end="")

    # ----
    elif i in range(27, 31):
        print("-", end="")

    # +
    elif i == 31:
        print("+", end="")

    # *
    elif i == 32:
        print("*", end="")

    # #
    elif i == 33:
        print("#", end="")

    # *******
    elif i in range(34, 41):
        print("*", end="")

    # ##
    elif i in [41, 42]:
        print("#", end="")

    # **
    elif i in [43, 44]:
        print("*", end="")

    # +
    elif i == 45:
        print("+", end="")

    # -
    elif i == 46:
        print("-", end="")

    # ::::
    elif i in range(47, 51):
        print(":", end="")

    # -
    elif i == 51:
        print("-", end="")

    # =
    elif i == 52:
        print("=", end="")

    # ***
    elif i in [53, 54, 55]:
        print("*", end="")

    # ####
    elif i in range(56, 60):
        print("#", end="")

    # %%%%%%%
    elif i in range(60, 67):
        print("%", end="")

    # @@
    elif i in [67, 68]:
        print("@", end="")

    # %
    elif i == 69:
        print("%", end="")

    # #
    elif i == 70:
        print("#", end="")

    # %
    elif i == 71:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 27
for i in range(101):

    # %%
    if i in [15, 16]:
        print("%", end="")

    # *
    elif i == 17:
        print("*", end="")

    # :
    elif i == 18:
        print(":", end="")

    # -
    elif i == 19:
        print("-", end="")

    # ::
    elif i in [20, 21]:
        print(":", end="")

    # :-
    elif i == 22:
        print(":", end="")
    elif i == 23:
        print("-", end="")

    # *
    elif i == 24:
        print("*", end="")

    # =
    elif i == 25:
        print("=", end="")

    # ------
    elif i in range(26, 32):
        print("-", end="")

    # ==
    elif i in [32, 33]:
        print("=", end="")

    # +++
    elif i in [34, 35, 36]:
        print("+", end="")

    # ****
    elif i in range(37, 41):
        print("*", end="")

    # +
    elif i == 41:
        print("+", end="")

    # *
    elif i == 42:
        print("*", end="")

    # +
    elif i == 43:
        print("+", end="")

    # ---
    elif i in [44, 45, 46]:
        print("-", end="")

    # ::
    elif i in [47, 48]:
        print(":", end="")

    # :-
    elif i == 49:
        print(":", end="")
    elif i == 50:
        print("-", end="")

    # =
    elif i == 51:
        print("=", end="")

    # +
    elif i == 52:
        print("+", end="")

    # *
    elif i == 53:
        print("*", end="")

    # #
    elif i == 54:
        print("#", end="")

    # **
    elif i in [55, 56]:
        print("*", end="")

    # #####
    elif i in range(57, 62):
        print("#", end="")

    # %%%%
    elif i in range(62, 66):
        print("%", end="")

    # @
    elif i == 66:
        print("@", end="")

    # %
    elif i == 67:
        print("%", end="")

    # ###
    elif i in [68, 69, 70]:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 28
for i in range(101):

    # %
    if i == 17:
        print("%", end="")

    # #
    elif i == 18:
        print("#", end="")

    # =
    elif i == 19:
        print("=", end="")

    # ::::
    elif i in range(20, 24):
        print(":", end="")

    # -
    elif i == 24:
        print("-", end="")

    # #
    elif i == 25:
        print("#", end="")

    # ==
    elif i in [26, 27]:
        print("=", end="")

    # --
    elif i in [28, 29]:
        print("-", end="")

    # ::::::::::::::::::
    elif i in range(30, 46):
        print(":", end="")

    # ---
    elif i in [46, 47, 48]:
        print("-", end="")

    # ::::
    elif i in range(49, 53):
        print(":", end="")

    # -
    elif i == 53:
        print("-", end="")

    # ===
    elif i in [54, 55, 56]:
        print("=", end="")

    # +
    elif i == 57:
        print("+", end="")

    # ****
    elif i in range(58, 62):
        print("*", end="")

    # ####
    elif i in range(62, 66):
        print("#", end="")

    # %%%%%%
    elif i in range(66, 72):
        print("%", end="")

    # *
    elif i == 72:
        print("*", end="")

    # %
    elif i == 73:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 29
for i in range(101):

    # %
    if i == 18:
        print("%", end="")

    # #
    elif i == 19:
        print("#", end="")

    # ----
    elif i in range(20, 24):
        print("-", end="")

    # =
    elif i == 24:
        print("=", end="")

    # #
    elif i == 25:
        print("#", end="")

    # ==
    elif i in [26, 27]:
        print("=", end="")

    # --
    elif i in [28, 29]:
        print("-", end="")

    # ::::::::: 
    elif i in range(30, 39):
        print(":", end="")

    # ...
    elif i in [39, 40, 41]:
        print(".", end="")

    # :
    elif i == 42:
        print(":", end="")

    # ---
    elif i in [43, 44, 45]:
        print("-", end="")

    # :::::
    elif i in range(46, 51):
        print(":", end="")

    # -
    elif i == 51:
        print("-", end="")

    # =
    elif i == 52:
        print("=", end="")

    # +
    elif i == 53:
        print("+", end="")

    # -
    elif i == 54:
        print("-", end="")

    # ::
    elif i in [55, 56]:
        print(":", end="")

    # :-
    elif i == 57:
        print(":", end="")
    elif i == 58:
        print("-", end="")

    # ::
    elif i in [59, 60]:
        print(":", end="")

    # ----
    elif i in range(61, 65):
        print("-", end="")

    # =
    elif i == 65:
        print("=", end="")

    # +
    elif i == 66:
        print("+", end="")

    # #
    elif i == 67:
        print("#", end="")

    # %
    elif i == 68:
        print("%", end="")

    # *
    elif i == 69:
        print("*", end="")

    # =
    elif i == 70:
        print("=", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 30
for i in range(101):

    # %
    if i == 19:
        print("%", end="")

    # +
    elif i == 20:
        print("+", end="")

    # -
    elif i == 21:
        print("-", end="")

    # ::
    elif i in [22, 23]:
        print(":", end="")

    # =
    elif i == 24:
        print("=", end="")

    # #
    elif i == 25:
        print("#", end="")

    # ==
    elif i in [26, 27]:
        print("=", end="")

    # --
    elif i in [28, 29]:
        print("-", end="")

    # ::::::::::
    elif i in range(30, 40):
        print(":", end="")

    # .
    elif i == 40:
        print(".", end="")

    # ::
    elif i in [41, 42]:
        print(":", end="")

    # :-
    elif i == 43:
        print(":", end="")
    elif i == 44:
        print("-", end="")

    # ::
    elif i in [45, 46]:
        print(":", end="")

    # ...
    elif i in [47, 48, 49]:
        print(".", end="")

    # ::
    elif i in [50, 51]:
        print(":", end="")

    # --
    elif i in [52, 53]:
        print("-", end="")

    # ==
    elif i in [54, 55]:
        print("=", end="")

    # ::
    elif i in [56, 57]:
        print(":", end="")

    # -:::
    elif i == 58:
        print("-", end="")
    elif i in [59, 60, 61]:
        print(":", end="")

    # ---
    elif i in [62, 63, 64]:
        print("-", end="")

    # =
    elif i == 65:
        print("=", end="")

    # *
    elif i == 66:
        print("*", end="")

    # %%
    elif i in [67, 68]:
        print("%", end="")

    # =
    elif i == 69:
        print("=", end="")

    # ##
    elif i in [70, 71]:
        print("#", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 31
for i in range(101):

    # %
    if i == 20:
        print("%", end="")

    # ---
    elif i in [21, 22, 23]:
        print("-", end="")

    # +
    elif i == 24:
        print("+", end="")

    # #
    elif i == 25:
        print("#", end="")

    # +
    elif i == 26:
        print("+", end="")

    # =
    elif i == 27:
        print("=", end="")

    # ---
    elif i in [28, 29, 30]:
        print("-", end="")

    # ::::::::::::::::::
    elif i in range(31, 45):
        print(":", end="")

    # -
    elif i == 45:
        print("-", end="")

    # =
    elif i == 46:
        print("=", end="")

    # ::
    elif i in [47, 48]:
        print(":", end="")

    # -
    elif i == 49:
        print("-", end="")

    # =
    elif i == 50:
        print("=", end="")

    # ++
    elif i in [51, 52]:
        print("+", end="")

    # --
    elif i in [53, 54]:
        print("-", end="")

    # +
    elif i == 55:
        print("+", end="")

    # ::
    elif i in [56, 57]:
        print(":", end="")

    # ------
    elif i in range(58, 64):
        print("-", end="")

    # =
    elif i == 64:
        print("=", end="")

    # +
    elif i == 65:
        print("+", end="")

    # #
    elif i == 66:
        print("#", end="")

    # %%%%%
    elif i in range(67, 72):
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 32
for i in range(101):

    # First 21 are @
    if i in range(0, 21):
        print("@", end="")

    # %+-:+%*=
    elif i == 21:
        print("%", end="")
    elif i == 22:
        print("+", end="")
    elif i == 23:
        print("-", end="")
    elif i == 24:
        print(":", end="")
    elif i == 25:
        print("+", end="")
    elif i == 26:
        print("%", end="")
    elif i == 27:
        print("*", end="")
    elif i == 28:
        print("=", end="")

    # --- (29–31)
    elif i in range(29, 32):
        print("-", end="")

    # :::::::::::::::: (32–45)
    elif i in range(32, 46):
        print(":", end="")

    # ---=-:---:--:::-----==*%%%%%
    elif i in range(46, 49):
        print("-", end="")
    elif i == 49:
        print("=", end="")
    elif i in range(50, 53):
        print("-", end="")
    elif i == 53:
        print(":", end="")
    elif i in range(54, 57):
        print("-", end="")
    elif i == 57:
        print(":", end="")
    elif i in range(58, 60):
        print("-", end="")
    elif i in range(60, 63):
        print(":", end="")
    elif i in range(63, 68):
        print("-", end="")
    elif i in range(68, 70):
        print("=", end="")
    elif i == 70:
        print("*", end="")
    elif i in range(71, 76):
        print("%", end="")

    # Remaining are @
    else:
        print("@", end="")

print()
# Row 33
for i in range(101):

    # First 22 are @
    if i in range(0, 22):
        print("@", end="")

    # #***%#=
    elif i == 22:
        print("#", end="")
    elif i in [23, 24, 25]:
        print("*", end="")
    elif i == 26:
        print("%", end="")
    elif i == 27:
        print("#", end="")
    elif i == 28:
        print("=", end="")

    # ------ (29–34)
    elif i in range(29, 35):
        print("-", end="")

    # ::::: (35–39)
    elif i in range(35, 40):
        print(":", end="")

    # -- (40–41)
    elif i in [40, 41]:
        print("-", end="")

    # =++ (42–44)
    elif i == 42:
        print("=", end="")
    elif i in [43, 44]:
        print("+", end="")

    # **## (45–48)
    elif i in [45, 46]:
        print("*", end="")
    elif i in [47, 48]:
        print("#", end="")

    # ++ (49–50)
    elif i in [49, 50]:
        print("+", end="")

    # #%#*=
    elif i == 51:
        print("#", end="")
    elif i == 52:
        print("%", end="")
    elif i == 53:
        print("#", end="")
    elif i == 54:
        print("*", end="")
    elif i == 55:
        print("=", end="")

    # :: (56–57)
    elif i in [56, 57]:
        print(":", end="")

    # ---- (58–61)
    elif i in range(58, 62):
        print("-", end="")

    # === (62–64)
    elif i in [62, 63, 64]:
        print("=", end="")

    # + (65)
    elif i == 65:
        print("+", end="")

    # #%%%% (66–70)
    elif i == 66:
        print("#", end="")
    elif i in range(67, 71):
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 34
for i in range(101):

    # First 21 are @
    if i in range(0, 21):
        print("@", end="")

    # %***%#*=
    elif i == 21:
        print("%", end="")
    elif i in [22, 23, 24]:
        print("*", end="")
    elif i == 25:
        print("%", end="")
    elif i == 26:
        print("#", end="")
    elif i == 27:
        print("*", end="")
    elif i == 28:
        print("=", end="")

    # ---- (29–32)
    elif i in range(29, 33):
        print("-", end="")

    # ::::- (33–37)
    elif i in range(33, 37):
        print(":", end="")
    elif i == 37:
        print("-", end="")

    # ++*#*++ (38–44)
    elif i in [38, 39]:
        print("+", end="")
    elif i == 40:
        print("*", end="")
    elif i == 41:
        print("#", end="")
    elif i == 42:
        print("*", end="")
    elif i in [43, 44]:
        print("+", end="")

    # == (45–46)
    elif i in [45, 46]:
        print("=", end="")

    # -- (47–48)
    elif i in [47, 48]:
        print("-", end="")

    # == (49–50)
    elif i in [49, 50]:
        print("=", end="")

    # *##%#* (51–56)
    elif i == 51:
        print("*", end="")
    elif i in [52, 53]:
        print("#", end="")
    elif i == 54:
        print("%", end="")
    elif i == 55:
        print("#", end="")
    elif i == 56:
        print("*", end="")

    # == (57–58)
    elif i in [57, 58]:
        print("=", end="")

    # -- (59–60)
    elif i in [59, 60]:
        print("-", end="")

    # == (61–62)
    elif i in [61, 62]:
        print("=", end="")

    # +*%#*% (63–68)
    elif i == 63:
        print("+", end="")
    elif i == 64:
        print("*", end="")
    elif i == 65:
        print("%", end="")
    elif i == 66:
        print("#", end="")
    elif i == 67:
        print("*", end="")
    elif i == 68:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 35
for i in range(101):

    # First 21 are @
    if i in range(0, 21):
        print("@", end="")

    # %**+
    elif i == 21:
        print("%", end="")
    elif i in [22, 23]:
        print("*", end="")
    elif i == 24:
        print("+", end="")

    # #%#+=+=
    elif i == 25:
        print("#", end="")
    elif i == 26:
        print("%", end="")
    elif i == 27:
        print("#", end="")
    elif i == 28:
        print("+", end="")
    elif i == 29:
        print("=", end="")
    elif i == 30:
        print("+", end="")
    elif i == 31:
        print("=", end="")

    # --- (32–34)
    elif i in range(32, 35):
        print("-", end="")

    # :- (35–36)
    elif i == 35:
        print(":", end="")
    elif i == 36:
        print("-", end="")

    # =++= (37–40)
    elif i == 37:
        print("=", end="")
    elif i in [38, 39]:
        print("+", end="")
    elif i == 40:
        print("=", end="")

    # ---== (41–45)
    elif i in range(41, 44):
        print("-", end="")
    elif i in [44, 45]:
        print("=", end="")

    # ------- (46–52)
    elif i in range(46, 53):
        print("-", end="")

    # =+###+ (53–58)
    elif i == 53:
        print("=", end="")
    elif i == 54:
        print("+", end="")
    elif i in [55, 56, 57]:
        print("#", end="")
    elif i == 58:
        print("+", end="")

    # === (59–61)
    elif i in [59, 60, 61]:
        print("=", end="")

    # +*#@@%% (62–68)
    elif i == 62:
        print("+", end="")
    elif i == 63:
        print("*", end="")
    elif i == 64:
        print("#", end="")
    elif i in [65, 66]:
        print("@", end="")
    elif i in [67, 68]:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
# Row 36
for i in range(101):

    # First 22 are @
    if i in range(0, 22):
        print("@", end="")

    # #*+*#%#*
    elif i == 22:
        print("#", end="")
    elif i == 23:
        print("*", end="")
    elif i == 24:
        print("+", end="")
    elif i == 25:
        print("*", end="")
    elif i == 26:
        print("#", end="")
    elif i == 27:
        print("%", end="")
    elif i == 28:
        print("#", end="")
    elif i == 29:
        print("*", end="")

    # ++=++=
    elif i in [30, 31]:
        print("+", end="")
    elif i == 32:
        print("=", end="")
    elif i in [33, 34]:
        print("+", end="")
    elif i == 35:
        print("=", end="")

    # -==-
    elif i == 36:
        print("-", end="")
    elif i in [37, 38]:
        print("=", end="")
    elif i == 39:
        print("-", end="")

    # :: (40–41)
    elif i in [40, 41]:
        print(":", end="")

    # --------- (42–50)
    elif i in range(42, 51):
        print("-", end="")

    # === (51–53)
    elif i in [51, 52, 53]:
        print("=", end="")

    # -=*#*==
    elif i == 54:
        print("-", end="")
    elif i == 55:
        print("=", end="")
    elif i == 56:
        print("*", end="")
    elif i == 57:
        print("#", end="")
    elif i == 58:
        print("*", end="")
    elif i in [59, 60]:
        print("=", end="")

    # +*#%@@%%
    elif i == 61:
        print("+", end="")
    elif i == 62:
        print("*", end="")
    elif i == 63:
        print("#", end="")
    elif i == 64:
        print("%", end="")
    elif i in [65, 66]:
        print("@", end="")
    elif i in [67, 68]:
        print("%", end="")

    # Rest are @
    else:
        print("@", end="")

print()
def generate_ascii():
    for row in range(37, 38):   # ONLY ROW 37
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 37 ----------
            if row == 37:
                if 0 <= column <= 22:
                    char = "@"
                elif column == 23:
                    char = "#"
                elif column == 24:
                    char = "*"
                elif column == 25:
                    char = "+"
                elif 26 <= column <= 27:
                    char = "*"
                elif column == 28:
                    char = "%"
                elif column == 29:
                    char = "%"
                elif column == 30:
                    char = "#"
                elif column == 31:
                    char = "*"
                elif column == 32:
                    char = "+"
                elif 33 <= column <= 35:
                    char = "="
                elif column == 36:
                    char = "-"
                elif column == 37:
                    char = "+"
                elif column == 38:
                    char = "="
                elif 39 <= column <= 44:
                    char = ":"
                elif 45 <= column <= 50:
                    char = "-"
                elif 51 <= column <= 52:
                    char = "="
                elif 53 <= column <= 55:
                    char = "-"
                elif column == 56:
                    char = "="
                elif column == 57:
                    char = "*"
                elif column == 58:
                    char = "+"
                elif column == 59:
                    char = "*"
                elif 60 <= column <= 61:
                    char = "#"
                elif 62 <= column <= 63:
                    char = "%"
                elif 64 <= column <= 65:
                    char = "%"
                elif 66 <= column <= 68:
                    char = "@"
                elif 69 <= column <= 70:
                    char = "%"
                elif 71 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(38, 39):   # ONLY ROW 38
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 38 ----------
            if row == 38:
                if 0 <= column <= 15:
                    char = "@"
                elif 16 <= column <= 17:
                    char = "%"
                elif 18 <= column <= 21:
                    char = "@"
                elif column == 22:
                    char = "#"
                elif 23 <= column <= 25:
                    char = "*"
                elif column == 26:
                    char = "+"
                elif column == 27:
                    char = "*"
                elif 28 <= column <= 29:
                    char = "%"
                elif column == 30:
                    char = "#"
                elif column == 31:
                    char = "+"
                elif 32 <= column <= 33:
                    char = "="
                elif column == 34:
                    char = "+"
                elif column == 35:
                    char = "="
                elif column == 36:
                    char = "-"
                elif 37 <= column <= 42:
                    char = ":"
                elif column == 43:
                    char = "-"
                elif column == 44:
                    char = "="
                elif column == 45:
                    char = "+"
                elif column == 46:
                    char = "="
                elif column == 47:
                    char = "="
                elif column == 48:
                    char = "+"
                elif 49 <= column <= 52:
                    char = "-"
                elif column == 53:
                    char = "="
                elif column == 54:
                    char = "+"
                elif column == 55:
                    char = "*"
                elif 56 <= column <= 57:
                    char = "#"
                elif 58 <= column <= 60:
                    char = "%"
                elif 61 <= column <= 63:
                    char = "@"
                elif 64 <= column <= 68:
                    char = "%"
                elif 69 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(39, 40):   # ONLY ROW 39
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 39 ----------
            if row == 39:
                if 0 <= column <= 10:
                    char = "@"
                elif 11 <= column <= 17:
                    char = "%"
                elif 18 <= column <= 19:
                    char = "@"
                elif column == 20:
                    char = "%"
                elif column == 21:
                    char = "#"
                elif 22 <= column <= 23:
                    char = "*"
                elif column == 24:
                    char = "#"
                elif 25 <= column <= 26:
                    char = "="
                elif column == 27:
                    char = "*"
                elif 28 <= column <= 29:
                    char = "%"
                elif column == 30:
                    char = "#"
                elif column == 31:
                    char = "*"
                elif 32 <= column <= 36:
                    char = "+"
                elif 37 <= column <= 38:
                    char = "-"
                elif 39 <= column <= 42:
                    char = ":"
                elif 43 <= column <= 44:
                    char = "."
                elif column == 45:
                    char = ":"
                elif 46 <= column <= 47:
                    char = "-"
                elif 48 <= column <= 49:
                    char = "="
                elif column == 50:
                    char = "-"
                elif column == 51:
                    char = ":"
                elif 52 <= column <= 54:
                    char = "-"
                elif 55 <= column <= 56:
                    char = "+"
                elif 57 <= column <= 60:
                    char = "#"
                elif 61 <= column <= 61:
                    char = "%"
                elif 62 <= column <= 67:
                    char = "@"
                elif 68 <= column <= 69:
                    char = "%"
                elif 70 <= column <= 71:
                    char = "@"
                elif 72 <= column <= 74:
                    char = "%"
                elif 75 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(40, 41):   # ONLY ROW 40
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 40 ----------
            if row == 40:
                if 0 <= column <= 2:
                    char = "%"
                elif 3 <= column <= 7:
                    char = "@"
                elif 8 <= column <= 17:
                    char = "%"
                elif 18 <= column <= 21:
                    char = "@"
                elif 22 <= column <= 23:
                    char = "%"
                elif 24 <= column <= 25:
                    char = "#"
                elif column == 26:
                    char = "="
                elif 27 <= column <= 29:
                    char = "-"
                elif column == 30:
                    char = "*"
                elif column == 31:
                    char = "#"
                elif column == 32:
                    char = "%"
                elif 33 <= column <= 36:
                    char = "#"
                elif column == 37:
                    char = "*"
                elif 38 <= column <= 39:
                    char = "="
                elif 40 <= column <= 44:
                    char = "-"
                elif column == 45:
                    char = "="
                elif column == 46:
                    char = "-"
                elif column == 47:
                    char = "="
                elif 48 <= column <= 49:
                    char = "+"
                elif column == 50:
                    char = "="
                elif column == 51:
                    char = "-"
                elif column == 52:
                    char = "="
                elif column == 53:
                    char = "+"
                elif column == 54:
                    char = "*"
                elif column == 55:
                    char = "#"
                elif 56 <= column <= 58:
                    char = "%"
                elif 59 <= column <= 70:
                    char = "@"
                elif 71 <= column <= 72:
                    char = "%"
                elif column == 73:
                    char = "#"
                elif 74 <= column <= 75:
                    char = "%"
                elif 76 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(41, 42):   # ONLY ROW 41
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 41 ----------
            if row == 41:
                if 0 <= column <= 2:
                    char = "#"
                elif 3 <= column <= 9:
                    char = "%"
                elif 10 <= column <= 12:
                    char = "#"
                elif 13 <= column <= 14:
                    char = "%"
                elif 15 <= column <= 15:
                    char = "@"
                elif 16 <= column <= 17:
                    char = "%"
                elif 18 <= column <= 24:
                    char = "@"
                elif column == 25:
                    char = "%"
                elif column == 26:
                    char = "="
                elif 27 <= column <= 30:
                    char = "-"
                elif column == 31:
                    char = "="
                elif column == 32:
                    char = "+"
                elif column == 33:
                    char = "*"
                elif column == 34:
                    char = "%"
                elif column == 35:
                    char = "#"
                elif column == 36:
                    char = "%"
                elif column == 37:
                    char = "#"
                elif column == 38:
                    char = "*"
                elif 39 <= column <= 43:
                    char = "+"
                elif 44 <= column <= 46:
                    char = "*"
                elif 47 <= column <= 48:
                    char = "+"
                elif 49 <= column <= 50:
                    char = "*"
                elif 51 <= column <= 54:
                    char = "#"
                elif 55 <= column <= 56:
                    char = "%"
                elif 57 <= column <= 59:
                    char = "%"
                elif 60 <= column <= 63:
                    char = "@"
                elif column == 64:
                    char = "%"
                elif column == 65:
                    char = "#"
                elif column == 66:
                    char = "%"
                elif 67 <= column <= 71:
                    char = "@"
                elif 72 <= column <= 75:
                    char = "%"
                elif column == 76:
                    char = "#"
                elif 77 <= column <= 78:
                    char = "%"
                elif 79 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(42, 43):   # ONLY ROW 42
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 42 ----------
            if row == 42:
                if 0 <= column <= 7:
                    char = "%"
                elif column == 8:
                    char = "#"
                elif column == 9:
                    char = "+"
                elif column == 10:
                    char = "#"
                elif 11 <= column <= 13:
                    char = "%"
                elif column == 14:
                    char = "@"
                elif 15 <= column <= 16:
                    char = "%"
                elif 17 <= column <= 25:
                    char = "@"
                elif column == 26:
                    char = "#"
                elif column == 27:
                    char = "="
                elif 28 <= column <= 34:
                    char = "-"
                elif column == 35:
                    char = "="
                elif column == 36:
                    char = "*"
                elif column == 37:
                    char = "#"
                elif 38 <= column <= 39:
                    char = "%"
                elif 40 <= column <= 45:
                    char = "#"
                elif 46 <= column <= 47:
                    char = "%"
                elif 48 <= column <= 51:
                    char = "#"
                elif column == 52:
                    char = "%"
                elif 53 <= column <= 54:
                    char = "#"
                elif 55 <= column <= 59:
                    char = "%"
                elif 60 <= column <= 65:
                    char = "@"
                elif 66 <= column <= 68:
                    char = "%"
                elif 69 <= column <= 70:
                    char = "@"
                elif 71 <= column <= 72:
                    char = "%"
                elif 73 <= column <= 74:
                    char = "@"
                elif 75 <= column <= 76:
                    char = "%"
                elif 77 <= column <= 78:
                    char = "#"
                elif column == 79:
                    char = "%"
                elif 80 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(43, 44):   # ONLY ROW 43
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 43 ----------
            if row == 43:
                if 0 <= column <= 4:
                    char = "@"
                elif 5 <= column <= 6:
                    char = "%"
                elif column == 7:
                    char = "#"
                elif 8 <= column <= 9:
                    char = "%"
                elif column == 10:
                    char = "#"
                elif column == 11:
                    char = "%"
                elif 12 <= column <= 13:
                    char = "@"
                elif 14 <= column <= 21:
                    char = "@"
                elif column == 22:
                    char = "%"
                elif column == 23:
                    char = "*"
                elif column == 24:
                    char = "+"
                elif 25 <= column <= 26:
                    char = "-"
                elif 27 <= column <= 29:
                    char = ":"
                elif column == 30:
                    char = "-"
                elif 31 <= column <= 32:
                    char = ":"
                elif 33 <= column <= 34:
                    char = "-"
                elif 35 <= column <= 37:
                    char = "="
                elif 38 <= column <= 39:
                    char = "#"
                elif 40 <= column <= 50:
                    char = "%"
                elif 51 <= column <= 53:
                    char = "#"
                elif 54 <= column <= 57:
                    char = "%"
                elif column == 58:
                    char = "#"
                elif column == 59:
                    char = "%"
                elif 60 <= column <= 63:
                    char = "@"
                elif 64 <= column <= 66:
                    char = "%"
                elif 67 <= column <= 68:
                    char = "@"
                elif 69 <= column <= 70:
                    char = "%"
                elif 71 <= column <= 72:
                    char = "#"
                elif 73 <= column <= 75:
                    char = "%"
                elif 76 <= column <= 78:
                    char = "#"
                elif 79 <= column <= 84:
                    char = "%"
                elif 85 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(44, 45):   # ONLY ROW 44
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 44 ----------
            if row == 44:
                if 0 <= column <= 5:
                    char = "@"
                elif 6 <= column <= 9:
                    char = "%"
                elif column == 10:
                    char = "+"
                elif 11 <= column <= 12:
                    char = "%"
                elif 13 <= column <= 15:
                    char = "@"
                elif 16 <= column <= 19:
                    char = "%"
                elif column == 20:
                    char = "#"
                elif column == 21:
                    char = "="
                elif column == 22:
                    char = ":"
                elif column == 23:
                    char = "-"
                elif column == 24:
                    char = "+"
                elif column == 25:
                    char = "="
                elif 26 <= column <= 27:
                    char = "-"
                elif 28 <= column <= 36:
                    char = ":"
                elif 37 <= column <= 38:
                    char = "-"
                elif column == 39:
                    char = "="
                elif column == 40:
                    char = "*"
                elif column == 41:
                    char = "#"
                elif 42 <= column <= 43:
                    char = "%"
                elif column == 44:
                    char = "#"
                elif 45 <= column <= 52:
                    char = "%"
                elif 53 <= column <= 54:
                    char = "#"
                elif 55 <= column <= 56:
                    char = "%"
                elif 57 <= column <= 58:
                    char = "#"
                elif 59 <= column <= 60:
                    char = "*"
                elif 61 <= column <= 62:
                    char = "#"
                elif column == 63:
                    char = "*"
                elif column == 64:
                    char = "%"
                elif 65 <= column <= 66:
                    char = "#"
                elif column == 67:
                    char = "*"
                elif column == 68:
                    char = "#"
                elif 69 <= column <= 70:
                    char = "%"
                elif 71 <= column <= 72:
                    char = "@"
                elif 73 <= column <= 74:
                    char = "%"
                elif column == 75:
                    char = "#"
                elif column == 76:
                    char = "*"
                elif column == 77:
                    char = "%"
                elif 78 <= column <= 82:
                    char = "@"
                elif 83 <= column <= 84:
                    char = "#"
                elif column == 85:
                    char = "%"
                elif 86 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(45, 46):   # ONLY ROW 45
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 45 ----------
            if row == 45:
                if column == 0:
                    char = "@"
                elif column == 1:
                    char = "#"
                elif column == 2:
                    char = "+"
                elif column == 3:
                    char = "="
                elif column == 4:
                    char = "+"
                elif column == 5:
                    char = "="
                elif column == 6:
                    char = "+"
                elif column == 7:
                    char = "*"
                elif column == 8:
                    char = "#"
                elif column == 9:
                    char = "%"
                elif column == 10:
                    char = "#"
                elif 11 <= column <= 13:
                    char = "%"
                elif column == 14:
                    char = "#"
                elif 15 <= column <= 16:
                    char = "*"
                elif column == 17:
                    char = "+"
                elif 18 <= column <= 19:
                    char = "."
                elif column == 20:
                    char = ":"
                elif 21 <= column <= 23:
                    char = "="
                elif 24 <= column <= 25:
                    char = "-"
                elif 26 <= column <= 40:
                    char = ":"
                elif 41 <= column <= 42:
                    char = "-"
                elif 43 <= column <= 44:
                    char = "="
                elif 45 <= column <= 46:
                    char = "+"
                elif 47 <= column <= 51:
                    char = "#"
                elif 52 <= column <= 53:
                    char = "*"
                elif column == 54:
                    char = "+"
                elif 55 <= column <= 59:
                    char = "="
                elif column == 60:
                    char = "*"
                elif 61 <= column <= 62:
                    char = "+"
                elif 63 <= column <= 64:
                    char = "+"
                elif column == 65:
                    char = "-"
                elif column == 66:
                    char = ":"
                elif 67 <= column <= 69:
                    char = "."
                elif column == 70:
                    char = "-"
                elif 71 <= column <= 72:
                    char = "%"
                elif 73 <= column <= 76:
                    char = "@"
                elif 77 <= column <= 80:
                    char = "%"
                elif 81 <= column <= 82:
                    char = "@"
                elif 83 <= column <= 87:
                    char = "%"
                elif 88 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(46, 47):   # ONLY ROW 46
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 46 ----------
            if row == 46:
                if column == 0:
                    char = "%"
                elif column == 1:
                    char = "+"
                elif column == 2:
                    char = "="
                elif column == 3:
                    char = "-"
                elif 4 <= column <= 5:
                    char = ":"
                elif 6 <= column <= 8:
                    char = "="
                elif 9 <= column <= 10:
                    char = "@"
                elif column == 11:
                    char = "%"
                elif column == 12:
                    char = "@"
                elif column == 13:
                    char = "%"
                elif column == 14:
                    char = "#"
                elif column == 15:
                    char = "*"
                elif column == 16:
                    char = "-"
                elif 17 <= column <= 20:
                    char = "."
                elif 21 <= column <= 24:
                    char = "="
                elif 25 <= column <= 26:
                    char = "-"
                elif 27 <= column <= 49:
                    char = ":"
                elif 50 <= column <= 58:
                    char = "-"
                elif column == 59:
                    char = "="
                elif column == 60:
                    char = "*"
                elif 61 <= column <= 63:
                    char = "+"
                elif column == 64:
                    char = "-"
                elif 65 <= column <= 68:
                    char = "."
                elif column == 69:
                    char = "-"
                elif 70 <= column <= 72:
                    char = "%"
                elif 73 <= column <= 75:
                    char = "@"
                elif 76 <= column <= 77:
                    char = "%"
                elif 78 <= column <= 79:
                    char = "@"
                elif 80 <= column <= 81:
                    char = "%"
                elif 82 <= column <= 83:
                    char = "@"
                elif 84 <= column <= 85:
                    char = "%"
                elif 86 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(47, 48):   # ONLY ROW 47
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 47 ----------
            if row == 47:
                if column == 0:
                    char = "-"
                elif 1 <= column <= 2:
                    char = ":"
                elif 3 <= column <= 5:
                    char = "-"
                elif 6 <= column <= 7:
                    char = "="
                elif 8 <= column <= 9:
                    char = "+"
                elif 10 <= column <= 11:
                    char = "%"
                elif column == 12:
                    char = "@"
                elif column == 13:
                    char = "%"
                elif column == 14:
                    char = "+"
                elif 15 <= column <= 19:
                    char = "."
                elif column == 20:
                    char = ":"
                elif column == 21:
                    char = "-"
                elif 22 <= column <= 23:
                    char = "="
                elif 24 <= column <= 25:
                    char = "-"
                elif 26 <= column <= 55:
                    char = ":"
                elif 56 <= column <= 57:
                    char = "-"
                elif column == 58:
                    char = "="
                elif column == 59:
                    char = "+"
                elif 60 <= column <= 61:
                    char = "="
                elif column == 62:
                    char = "+"
                elif column == 63:
                    char = "-"
                elif 64 <= column <= 68:
                    char = "."
                elif column == 69:
                    char = "="
                elif column == 70:
                    char = "-"
                elif column == 71:
                    char = "*"
                elif 72 <= column <= 73:
                    char = "%"
                elif 74 <= column <= 75:
                    char = "@"
                elif 76 <= column <= 77:
                    char = "%"
                elif column == 78:
                    char = "#"
                elif 79 <= column <= 80:
                    char = "%"
                elif column == 81:
                    char = "@"
                elif column == 82:
                    char = "%"
                elif 83 <= column <= 84:
                    char = "@"
                elif 85 <= column <= 86:
                    char = "%"
                elif 87 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(48, 49):   # ONLY ROW 48
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 48 ----------
            if row == 48:
                if 0 <= column <= 3:
                    char = ":"
                elif 4 <= column <= 5:
                    char = "-"
                elif 6 <= column <= 8:
                    char = "="
                elif column == 9:
                    char = "-"
                elif 10 <= column <= 11:
                    char = "="
                elif 12 <= column <= 13:
                    char = "-"
                elif column == 14:
                    char = "="
                elif column == 15:
                    char = "+"
                elif column == 16:
                    char = "*"
                elif column == 17:
                    char = "+"
                elif column == 18:
                    char = ":"
                elif 19 <= column <= 20:
                    char = "."
                elif 21 <= column <= 22:
                    char = "-"
                elif column == 23:
                    char = "="
                elif column == 24:
                    char = "-"
                elif 25 <= column <= 26:
                    char = "."
                elif 27 <= column <= 56:
                    char = ":"
                elif 57 <= column <= 59:
                    char = "-"
                elif column == 60:
                    char = ":"
                elif column == 61:
                    char = "="
                elif column == 62:
                    char = "-"
                elif column == 63:
                    char = "="
                elif column == 64:
                    char = "."
                elif 65 <= column <= 68:
                    char = "."
                elif 69 <= column <= 72:
                    char = ":"
                elif 73 <= column <= 75:
                    char = "-"
                elif column == 76:
                    char = ":"
                elif column == 77:
                    char = "+"
                elif column == 78:
                    char = "%"
                elif column == 79:
                    char = "*"
                elif 80 <= column <= 82:
                    char = "-"
                elif column == 83:
                    char = "+"
                elif column == 84:
                    char = "%"
                elif 85 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(49, 50):   # ONLY ROW 49
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 49 ----------
            if row == 49:
                if 0 <= column <= 3:
                    char = ":"
                elif 4 <= column <= 10:
                    char = "-"
                elif column == 11:
                    char = ":"
                elif 12 <= column <= 15:
                    char = "-"
                elif column == 16:
                    char = "+"
                elif column == 17:
                    char = "*"
                elif column == 18:
                    char = "-"
                elif 19 <= column <= 20:
                    char = "."
                elif 21 <= column <= 23:
                    char = "-"
                elif column == 24:
                    char = "="
                elif column == 25:
                    char = ":"
                elif 26 <= column <= 29:
                    char = "."
                elif 30 <= column <= 31:
                    char = ":"
                elif 32 <= column <= 33:
                    char = "."
                elif 34 <= column <= 37:
                    char = ":"
                elif 38 <= column <= 55:
                    char = ":"
                elif column == 56:
                    char = "."
                elif 57 <= column <= 59:
                    char = "="
                elif column == 60:
                    char = "-"
                elif 61 <= column <= 67:
                    char = "."
                elif 68 <= column <= 71:
                    char = ":"
                elif 72 <= column <= 73:
                    char = "-"
                elif column == 74:
                    char = "="
                elif 75 <= column <= 79:
                    char = ":"
                elif column == 80:
                    char = "-"
                elif column == 81:
                    char = "#"
                elif 82 <= column <= 83:
                    char = "%"
                elif 84 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(50, 51):   # ONLY ROW 50
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 50 ----------
            if row == 50:
                if 0 <= column <= 7:
                    char = ":"
                elif 8 <= column <= 14:
                    char = "-"
                elif column == 15:
                    char = "%"
                elif column == 16:
                    char = "="
                elif 17 <= column <= 19:
                    char = "."
                elif column == 20:
                    char = "-"
                elif column == 21:
                    char = ":"
                elif column == 22:
                    char = "-"
                elif column == 23:
                    char = "="
                elif column == 24:
                    char = "-"
                elif 25 <= column <= 39:
                    char = "."
                elif 40 <= column <= 51:
                    char = ":"
                elif 52 <= column <= 54:
                    char = "."
                elif 55 <= column <= 56:
                    char = ":"
                elif 57 <= column <= 60:
                    char = "="
                elif 61 <= column <= 62:
                    char = "-"
                elif column == 63:
                    char = ":"
                elif 64 <= column <= 70:
                    char = "."
                elif 71 <= column <= 74:
                    char = ":"
                elif column == 75:
                    char = "-"
                elif 76 <= column <= 77:
                    char = "="
                elif column == 78:
                    char = "-"
                elif 79 <= column <= 80:
                    char = ":"
                elif 81 <= column <= 82:
                    char = "."
                elif column == 83:
                    char = "-"
                elif column == 84:
                    char = "="
                elif column == 85:
                    char = "+"
                elif column == 86:
                    char = "="
                elif column == 87:
                    char = "#"
                elif 88 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(51, 52):   # ONLY ROW 51
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 51 ----------
            if row == 51:
                if 0 <= column <= 7:
                    char = ":"
                elif 8 <= column <= 10:
                    char = "-"
                elif column == 11:
                    char = "+"
                elif column == 12:
                    char = "*"
                elif 13 <= column <= 14:
                    char = "="
                elif column == 15:
                    char = "#"
                elif column == 16:
                    char = "*"
                elif 17 <= column <= 19:
                    char = "."
                elif column == 20:
                    char = "-"
                elif column == 21:
                    char = "."
                elif column == 22:
                    char = ":"
                elif column == 23:
                    char = "="
                elif 24 <= column <= 25:
                    char = "-"
                elif 26 <= column <= 39:
                    char = "."
                elif 40 <= column <= 42:
                    char = ":"
                elif 43 <= column <= 51:
                    char = "."
                elif 52 <= column <= 53:
                    char = ":"
                elif 54 <= column <= 55:
                    char = "."
                elif 56 <= column <= 58:
                    char = ":"
                elif 59 <= column <= 60:
                    char = "-"
                elif 61 <= column <= 62:
                    char = "="
                elif 63 <= column <= 64:
                    char = "-"
                elif 65 <= column <= 66:
                    char = ":"
                elif 67 <= column <= 68:
                    char = "."
                elif 69 <= column <= 75:
                    char = ":"
                elif 76 <= column <= 80:
                    char = "-"
                elif column == 81:
                    char = ":"
                elif column == 82:
                    char = "-"
                elif column == 83:
                    char = "="
                elif column == 84:
                    char = "-"
                elif 85 <= column <= 86:
                    char = ":"
                elif column == 87:
                    char = "-"
                elif column == 88:
                    char = "="
                elif column == 89:
                    char = "*"
                elif 90 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(52, 53):   # ONLY ROW 52
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 52 ----------
            if row == 52:
                if 0 <= column <= 9:
                    char = ":"
                elif column == 10:
                    char = "-"
                elif column == 11:
                    char = "="
                elif 12 <= column <= 14:
                    char = "-"
                elif 15 <= column <= 16:
                    char = "="
                elif 17 <= column <= 18:
                    char = "+"
                elif column == 19:
                    char = "-"
                elif column == 20:
                    char = "."
                elif column == 21:
                    char = "-"
                elif column == 22:
                    char = "."
                elif 23 <= column <= 25:
                    char = "-"
                elif column == 26:
                    char = ":"
                elif 27 <= column <= 45:
                    char = "."
                elif column == 46:
                    char = "-"
                elif column == 47:
                    char = ":"
                elif column == 48:
                    char = "-"
                elif column == 49:
                    char = ":"
                elif 50 <= column <= 52:
                    char = "-"
                elif column == 53:
                    char = "."
                elif column == 54:
                    char = "-"
                elif 55 <= column <= 57:
                    char = "="
                elif 58 <= column <= 60:
                    char = ":"
                elif 61 <= column <= 68:
                    char = "."
                elif 69 <= column <= 75:
                    char = ":"
                elif column == 76:
                    char = "-"
                elif column == 77:
                    char = "="
                elif 78 <= column <= 81:
                    char = "-"
                elif 82 <= column <= 85:
                    char = ":"
                elif 86 <= column <= 87:
                    char = "-"
                elif column == 88:
                    char = "#"
                elif 89 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
def generate_ascii():
    for row in range(53, 54):   # ONLY ROW 53
        line = ""

        for column in range(101):
            char = " "

            # ---------- ROW 53 ----------
            if row == 53:
                if 0 <= column <= 10:
                    char = ":"
                elif 11 <= column <= 17:
                    char = "-"
                elif column == 18:
                    char = "*"
                elif column == 19:
                    char = "+"
                elif column == 20:
                    char = "."
                elif column == 21:
                    char = "-"
                elif column == 22:
                    char = ":"
                elif 23 <= column <= 24:
                    char = "."
                elif 25 <= column <= 27:
                    char = "-"
                elif column == 28:
                    char = ":"
                elif 29 <= column <= 46:
                    char = "."
                elif 47 <= column <= 52:
                    char = ":"
                elif column == 53:
                    char = "-"
                elif column == 54:
                    char = ":"
                elif column == 55:
                    char = "."
                elif column == 56:
                    char = ":"
                elif 57 <= column <= 58:
                    char = "-"
                elif column == 59:
                    char = "="
                elif column == 60:
                    char = "-"
                elif column == 61:
                    char = "."
                elif 62 <= column <= 70:
                    char = ":"
                elif 71 <= column <= 73:
                    char = "-"
                elif 74 <= column <= 84:
                    char = ":"
                elif 85 <= column <= 87:
                    char = "-"
                elif column == 88:
                    char = "+"
                elif column == 89:
                    char = "%"
                elif 90 <= column <= 100:
                    char = "@"

            line += char

        print(line)


generate_ascii()
