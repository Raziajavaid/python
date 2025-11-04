{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "f13d131b-3a27-4c51-91fc-3751eb127955",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "13"
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "                      #lec 3\n",
    "\n",
    "                  # variable\n",
    "\n",
    "\n",
    "\n",
    "(4&12)+9"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "23a39cff-c615-4d08-b942-7bf9dcedda12",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "str"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "name_of_instructor = \"Kiran Khursheed\"\n",
    "name_of_instructor\n",
    "type(name_of_instructor) # data type str\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "64c46af1-d31c-4991-bc6d-4023e6e6aeac",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "list"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "no_of_lectures = [32.5, 66]\n",
    "no_of_lectures\n",
    "type(no_of_lectures)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "4c4446cb-60d1-4579-9c69-ed270c23735c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "range"
      ]
     },
     "execution_count": 17,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "a = range(10) \n",
    "type(a)\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "ac74a34c-ad25-44e8-8e6c-010e7a6b08a2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "a =  5  b =  3.2  c =  Hello\n"
     ]
    }
   ],
   "source": [
    "#Assigning multiple values to multiple variables\n",
    "a, b, c = 5, 3.2, \"Hello\" \n",
    "print ('a = ',a,' b = ',b,' c = ',c)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "854bfa1e-a405-4013-bc92-df13bc779013",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'str'>\n",
      "<class 'int'>\n",
      "<class 'float'>\n",
      "<class 'float'>\n"
     ]
    }
   ],
   "source": [
    "# to check the type of variable\n",
    "name = \"razia\"\n",
    "print( type(name))\n",
    "x = 234\n",
    "print(type(x))\n",
    "y = 5.321\n",
    "print( type(y))\n",
    "z = 2.3\n",
    "print(type(z))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 34,
   "id": "b944e29f-6937-4187-bd88-6941b3d687de",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(4316645000, 4406636656, 4406633712)"
      ]
     },
     "execution_count": 34,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "x = 234 \n",
    "y = 5.321\n",
    "z = 2.9\n",
    "id(x),id(y),id(z)\n",
    "#check the id"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b5d51baf-3757-4d23-bc20-91b975549ed9",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 35,
   "id": "4eed1f01-ea3d-4d6e-9a0b-5db82efae743",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "4320515904"
      ]
     },
     "execution_count": 35,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "var1 = \"Python\"\n",
    "id(var1)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 37,
   "id": "05732a30-7125-499d-a740-370a1b8c297b",
   "metadata": {
    "scrolled": true
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['In', 'Out', '_', '_1', '_13', '_17', '_2', '_21', '_24', '_28', '_29', '_3', '_30', '_31', '_32', '_33', '_34', '_35', '_4', '_5', '_6', '_9', '__', '___', '__builtin__', '__builtins__', '__doc__', '__loader__', '__name__', '__package__', '__session__', '__spec__', '_dh', '_i', '_i1', '_i10', '_i11', '_i12', '_i13', '_i14', '_i15', '_i16', '_i17', '_i18', '_i19', '_i2', '_i20', '_i21', '_i22', '_i23', '_i24', '_i25', '_i26', '_i27', '_i28', '_i29', '_i3', '_i30', '_i31', '_i32', '_i33', '_i34', '_i35', '_i36', '_i37', '_i4', '_i5', '_i6', '_i7', '_i8', '_i9', '_ih', '_ii', '_iii', '_oh', 'a', 'b', 'c', 'exit', 'get_ipython', 'name', 'name_of_instructor', 'no_of_lectures', 'open', 'quit', 'var1', 'x', 'y', 'z']\n",
      "['In', 'Out', '_', '_1', '_13', '_17', '_2', '_21', '_24', '_28', '_29', '_3', '_30', '_31', '_32', '_33', '_34', '_35', '_4', '_5', '_6', '_9', '__', '___', '__builtin__', '__builtins__', '__doc__', '__loader__', '__name__', '__package__', '__session__', '__spec__', '_dh', '_i', '_i1', '_i10', '_i11', '_i12', '_i13', '_i14', '_i15', '_i16', '_i17', '_i18', '_i19', '_i2', '_i20', '_i21', '_i22', '_i23', '_i24', '_i25', '_i26', '_i27', '_i28', '_i29', '_i3', '_i30', '_i31', '_i32', '_i33', '_i34', '_i35', '_i36', '_i37', '_i4', '_i5', '_i6', '_i7', '_i8', '_i9', '_ih', '_ii', '_iii', '_oh', 'a', 'b', 'c', 'exit', 'get_ipython', 'name', 'name_of_instructor', 'no_of_lectures', 'open', 'quit', 'x', 'y', 'z']\n"
     ]
    }
   ],
   "source": [
    "print(dir()) #A module’s attributes are the variables, functions, classes, or metadata stored inside that module\n",
    "del var1 #del var1Deletes the variable var1 from the current namespace (removes its name binding).\n",
    "print(dir())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 41,
   "id": "0e06c867-6c8b-46bd-b70e-e8e4f925f7d7",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt', 'ceil', 'comb', 'copysign', 'cos', 'cosh', 'degrees', 'dist', 'e', 'erf', 'erfc', 'exp', 'exp2', 'expm1', 'fabs', 'factorial', 'floor', 'fma', 'fmod', 'frexp', 'fsum', 'gamma', 'gcd', 'hypot', 'inf', 'isclose', 'isfinite', 'isinf', 'isnan', 'isqrt', 'lcm', 'ldexp', 'lgamma', 'log', 'log10', 'log1p', 'log2', 'modf', 'nan', 'nextafter', 'perm', 'pi', 'pow', 'prod', 'radians', 'remainder', 'sin', 'sinh', 'sqrt', 'sumprod', 'tan', 'tanh', 'tau', 'trunc', 'ulp']\n"
     ]
    }
   ],
   "source": [
    "#import math\n",
    "import math\n",
    "print(dir(math))\n",
    "    \n",
    "#returns a list of all attributes (names) defined inside the math module\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 67,
   "id": "95af83ca-b73f-47b5-8bcd-2b3a8203bbae",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4\n",
      "razia\n",
      "1\n",
      "2\n",
      "3\n",
      "0\n",
      "0\n",
      "0\n",
      "21\n",
      "7\n",
      "12\n"
     ]
    }
   ],
   "source": [
    "name = 'razia' #create  variable\n",
    "age=4\n",
    "print(age)# check /print the value of variable\n",
    "print(name)\n",
    "a,b,c=1,2,3 #create multiple variable in assign\n",
    "print(a)\n",
    "print(b)\n",
    "print(c)\n",
    "a = b = c = 0 # variable with same value\n",
    "a = b = c = 0\n",
    "print(a)\n",
    "print(b)\n",
    "print(c)\n",
    "age = 20\n",
    "age = 21  # changed to 21\n",
    "print(age)\n",
    "\n",
    "count = 5   # modifying the previous value\n",
    "count = count +1 \n",
    "count += 1\n",
    "print(count)\n",
    "count = 5   \n",
    "count = count +1 \n",
    "count += count   #The variable doubles its value in the last step\n",
    "print(count)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "01e954fd-a849-400c-a41d-c51d3a085806",
   "metadata": {},
   "outputs": [],
   "source": [
    "name = \"Alice\"        # starts with a letter\n",
    "_age = 25             # starts with underscore\n",
    "user2 = \"John\"        # contains digits (not at the start)\n",
    "total_score = 98      # uses underscore for clarity\n",
    "MAX_SPEED = 120       # constant-style name (all caps)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b26c0bda-d2f1-4f3f-8d58-c666f1331823",
   "metadata": {},
   "outputs": [],
   "source": [
    "2nd_place = \"Bob\"     # ❌ starts with a digit\n",
    "class = \"Math\"        # ❌ 'class' is a reserved keyword\n",
    "user-name = \"Kate\"    # ❌ hyphen is not allowed\n",
    "first name = \"Ali\"    # ❌ space is not allowed\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 68,
   "id": "c88c03dd-1753-4861-beed-261a53d51068",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'int'>\n",
      "<class 'str'>\n"
     ]
    }
   ],
   "source": [
    "x = 42\n",
    "print(type(x))   # <class 'int'>\n",
    "\n",
    "y = \"hello\"\n",
    "print(type(y))   # <class 'str'>\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 69,
   "id": "e3d4dac1-f87d-47f9-91c0-1b3abd00003e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'int'>\n",
      "<class 'float'>\n",
      "<class 'complex'>\n",
      "<class 'bool'>\n",
      "<class 'complex'>\n"
     ]
    }
   ],
   "source": [
    "                 # number\n",
    "\n",
    "w = 10\n",
    "x = 20.5\n",
    "y = complex(3, 2)  \n",
    "u = 3 + 2j\n",
    "z = True\n",
    "print(type(w))\n",
    "print(type(x))\n",
    "print(type(y))\n",
    "print(type(z))\n",
    "print(type(u))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "id": "1c58ef14-7c61-4998-9416-cc51b6e34233",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "False\n",
      "<class 'bool'>\n"
     ]
    }
   ],
   "source": [
    "y = 10 > 100 # bool\n",
    "print(y)\n",
    "print(type(y))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 76,
   "id": "842bb149-6bfe-4da1-89ec-56d6d8e8462e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "x is False\n",
      "y is False\n"
     ]
    }
   ],
   "source": [
    "\"\"\"\n",
    "boolean data type in Python?\n",
    "In Python, True represents the value as 1 and False as 0. \n",
    "\"\"\"\n",
    "x = (1==False) # false/true is a keyword\n",
    "y = (-1 ==True)\n",
    "print(\"x is\", x)\n",
    "print(\"y is\", y)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 92,
   "id": "6ab3a668-da3f-460e-a80c-bc4bfb803e50",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "a 10\n",
      "b  9\n"
     ]
    }
   ],
   "source": [
    " \n",
    "a = True + 9\n",
    "b = False + 9\n",
    "print (\"a\", a)\n",
    "print (\"b \",b) "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 93,
   "id": "55e3da7c-7764-4425-8087-09f8af7b5fb4",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "False"
      ]
     },
     "execution_count": 93,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "bool(None)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 100,
   "id": "39280f98-cd18-4414-89d6-6fe5293ba9a2",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "False"
      ]
     },
     "execution_count": 100,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "\n",
    "\n",
    "bool(\"\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 102,
   "id": "6ee021aa-5754-473e-b986-b45292630522",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "False"
      ]
     },
     "execution_count": 102,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "bool([])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 104,
   "id": "7b42ee00-9671-4a4f-8e41-c645b6c6ed1c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "False"
      ]
     },
     "execution_count": 104,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "bool(\"\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 119,
   "id": "dad84ad0-950f-42e2-8969-5a178842ed45",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(bool, True)"
      ]
     },
     "execution_count": 119,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "a = 2+3\n",
    "b = 2+3.0\n",
    "\n",
    "c = 3 * 5\n",
    "d = 3 * 5.0\n",
    "\n",
    "e = 4/2\n",
    "f= 4/2.0\n",
    "type(a), type (b)  #implicit\n",
    "type(c), type(d)\n",
    "type(e), type(f)  \n",
    "x = '21'\n",
    "type(x), x\n",
    "y = int(x)\n",
    "type(y), y\n",
    "z = bool(-5)\n",
    "type(z), z\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 120,
   "id": "818baab7-4d06-4b05-bdaf-d86b9fe806cc",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "14"
      ]
     },
     "execution_count": 120,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "2 + 3 + 9 \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 121,
   "id": "52068f58-7fa2-418e-80fc-5b034714fc10",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "2"
      ]
     },
     "execution_count": 121,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "100 % 7 #remainder modolu\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 122,
   "id": "be8849b3-e64c-4dc5-99dc-2f056d83456e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "14"
      ]
     },
     "execution_count": 122,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "100 // 7 # floor division round off \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 123,
   "id": "57cb6e40-9083-44af-8c55-b58fa6e0befc",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "1.53125"
      ]
     },
     "execution_count": 123,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "((2 + 5) * (17 - 3)) / (4 ** 3)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 124,
   "id": "05150c48-a3e3-488b-8935-bda24fbdd6a5",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Fibonacci Series:  0 1 1 2 3 5 8 \n"
     ]
    }
   ],
   "source": [
    "def fibo_series(n=5):\n",
    "    a=1\n",
    "    b=1\n",
    "    print(\"Fibonacci Series: \", end=' ')\n",
    "    if n<1:\n",
    "        print(\"Incorrect input\")\n",
    "    elif n==1:\n",
    "        print('0', end=' ')\n",
    "    elif n==2:\n",
    "        print('0','1', end=' ')\n",
    "    else:\n",
    "        print('0',a,b,end=' ')\n",
    "        for i in range(n-3):\n",
    "            c = a + b\n",
    "            print(c, end=' ')\n",
    "            a = b  \n",
    "            b = c\n",
    "        print()       \n",
    "         \n",
    "fibo_series(7)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1599f3d2-efc5-4d04-a759-57196e21b7f4",
   "metadata": {},
   "outputs": [],
   "source": [
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "ca7be1ed-c3ba-4ef7-a34b-3c4446976941",
   "metadata": {},
   "outputs": [],
   "source": [
    "a = 15\n",
    "b = 22\n",
    "\n",
    "a = a * b   \n",
    "b = a // b  \n",
    "a = a // b  \n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "f07f0477-ff40-48af-8e4a-e9149e23ce5c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Final price: 1101.6\n"
     ]
    }
   ],
   "source": [
    "# Given values\n",
    "price = 1200\n",
    "discount_rate = 15      # 15%\n",
    "extra_rate = 8          # 8% on discounted price\n",
    "\n",
    "\n",
    "discounted_price = price - (price * discount_rate / 100)\n",
    "\n",
    "final_price = discounted_price + (discounted_price * extra_rate / 100)\n",
    "\n",
    "print(\"Final price:\", final_price)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "78f16733-e727-417e-a183-5ae239b9ff5e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Middle number: 18\n"
     ]
    }
   ],
   "source": [
    "a, b, c = 12, 25, 18\n",
    "\n",
    "middle = sorted([a, b, c])[1]   #12 smallest ,25 largest ,18 in middle\n",
    "print(\"Middle number:\", middle)\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "789d72da-03a1-4359-85e2-3db1e31f4e50",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "62d76cfa-8ad4-40df-a5b1-244055ff73cf",
   "metadata": {
    "scrolled": true
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Thousands: 4\n",
      "Hundreds : 7\n",
      "Tens     : 8\n",
      "Ones     : 2\n"
     ]
    }
   ],
   "source": [
    "num = 4782\n",
    "\n",
    "thousands = num // 1000            \n",
    "hundreds  = (num // 100) % 10      \n",
    "tens      = (num // 10) % 10       \n",
    "ones      = num % 10              \n",
    "\n",
    "print(\"Thousands:\", thousands)\n",
    "print(\"Hundreds :\", hundreds)\n",
    "print(\"Tens     :\", tens)\n",
    "print(\"Ones     :\", ones)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "9d5eab2a-d167-4b8d-8374-aa8492936eff",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "True\n"
     ]
    }
   ],
   "source": [
    "\n",
    "n=20\n",
    "result = (n%2==0) and  (n%5==0)\n",
    "print(result)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "e7cfe381-39de-4531-aad1-df8665bf192e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter x:  20\n",
      "Enter y:  30\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "True\n"
     ]
    }
   ],
   "source": [
    "x = int(input(\"Enter x: \"))\n",
    "y = int(input(\"Enter y: \"))\n",
    "\n",
    "print((10 < x < 50) and (10 < y < 50))\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "890c2a32-db5d-4cae-9688-b8d769fb6fed",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Middle number: 18\n"
     ]
    }
   ],
   "source": [
    "a, b, c = 12, 25, 18\n",
    "\n",
    "\n",
    "\n",
    "middle = (\n",
    "    (a * ((b <= a and a <= c) or (c <= a and a <= b))) or\n",
    "    (b * ((a <= b and b <= c) or (c <= b and b <= a))) or\n",
    "    (c * ((a <= c and c <= b) or (b <= c and c <= a)))\n",
    ")\n",
    "\n",
    "print(\"Middle number:\", middle)\n",
    "\n",
    "    \n",
    "\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 45,
   "id": "985993f3-cf18-461b-a663-c75890a52bd9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "t1: (1, 'hello', [8, 'not ok', 6], (1, 2, 'bye'), 5.5)\n",
      "type is t1: <class 'tuple'>\n",
      "not ok\n",
      "learing fun kiran\n",
      "<class 'str'>\n",
      "('sana', 'iqra', 'fiza')\n",
      "<class 'tuple'>\n"
     ]
    }
   ],
   "source": [
    "#tuple --- immutable (allow duplicate elements , not mdofiucation,nested tuple, ordered hoty h (start 0),not changed )\n",
    "t1= (1,'hello',[8,'ok',6],(1,2,'bye'),5.5)\n",
    "t1[2][1]='not ok'\n",
    "\n",
    "print('t1:',t1)\n",
    "print(\"type is t1:\",type(t1))\n",
    "print(t1[2][1])\n",
    "\n",
    "#paking and unpKING---(single veriablee m values ko pack kr dia)\n",
    "\n",
    "#unpaking-----\n",
    "t1=('learing','is','fun','with','kiran')\n",
    "a,b,c,d,e=t1\n",
    "print(a,c,e)\n",
    "print(type(a))\n",
    "\n",
    "#packing---\n",
    "t2='sana','iqra','fiza'\n",
    "print(t2)\n",
    "print(type(t2))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "id": "fbe4e705-49f4-4ba3-82e0-25363ae64491",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['learing', 'is', 'fun', 'with', 'kiran']\n",
      "<class 'list'>\n"
     ]
    }
   ],
   "source": [
    "t1 = ('learing', 'is', 'fun', 'with', 'kiran')\n",
    "\n",
    "# Explicitly cast tuple -> list\n",
    "list_version = list(t1)          # <-- explicit type casting\n",
    "print(list_version)              # ['learing', 'is', 'fun', 'with', 'kiran']\n",
    "print(type(list_version))        # <class 'list'>\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 53,
   "id": "444d73df-27c9-4bc6-9181-b0686f80ddec",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "5.5\n",
      "(10, 'Khursheed')\n",
      "r\n",
      "e\n",
      "5.5\n",
      "t1.index(0): 0\n"
     ]
    }
   ],
   "source": [
    "t1 = (\"kiran\",30,5.5,(10,'Khursheed'))\n",
    "print(t1[2])\n",
    "print(t1[3])\n",
    "print(t1[0][2])\n",
    "print(t1[3][1][7])\n",
    "print(t1[2])\n",
    "print(\"t1.index(0):\",t1.index('kiran'))\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 65,
   "id": "233b2f79-b336-4f54-8981-f957898e90b6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "mytuple: (27, 4, 5, 'kiran', 64, 'sana', 20, 'aqsa', 'kiran')\n",
      "mytuple.index(3): 4\n"
     ]
    }
   ],
   "source": [
    "#indexing--->\n",
    "mytuple=(27,4,5, 'kiran', 64 , 'sana',20, 'aqsa', 'kiran')\n",
    "print('mytuple:',mytuple)\n",
    "print('mytuple.index(3):',mytuple.index(64))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 69,
   "id": "25faf95e-0109-4b91-8fb0-bf4b87a73b2b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('i', 'h', 'g', 'f', 'e', 'd', 'c', 'b', 'a')\n",
      "('f', 'e', 'd', 'c')\n",
      "()\n",
      "('i', 'g', 'e', 'c', 'a')\n"
     ]
    }
   ],
   "source": [
    "t1 = ('a','b','c','d','e','f','g','h','i')\n",
    "\n",
    "# reverse slicing\n",
    "print (t1[::-1])\n",
    "print (t1[5:1:-1])\n",
    "print (t1[2:10:-1])\n",
    "print (t1[::-2])\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "id": "bace2f01-9325-4ad2-a46e-6efd96074134",
   "metadata": {},
   "outputs": [
    {
     "ename": "NameError",
     "evalue": "name 't' is not defined",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mNameError\u001b[0m                                 Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[70], line 2\u001b[0m\n\u001b[1;32m      1\u001b[0m t1 \u001b[38;5;241m=\u001b[39m(\u001b[38;5;241m123456\u001b[39m)\n\u001b[0;32m----> 2\u001b[0m t[\u001b[38;5;241m2\u001b[39m:\u001b[38;5;241m4\u001b[39m]\u001b[38;5;241m=\u001b[39m[\u001b[38;5;124m'\u001b[39m\u001b[38;5;124ma\u001b[39m\u001b[38;5;124m'\u001b[39m,\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mb\u001b[39m\u001b[38;5;124m'\u001b[39m,\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mc\u001b[39m\u001b[38;5;124m'\u001b[39m]\n",
      "\u001b[0;31mNameError\u001b[0m: name 't' is not defined"
     ]
    }
   ],
   "source": [
    "t1 =(1,2,3,4,5,6)\n",
    "t[2:4]=['a','b','c'] # error"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 74,
   "id": "ef2d65dd-7214-43e3-a9fc-056fec65ce9e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "(1, 2, 3, 1, 2, 3, 1, 2, 3)\n"
     ]
    }
   ],
   "source": [
    "a =(1,2,3)\n",
    "b = a+(4,5)\n",
    "c=(0,)+b\n",
    "a,b,c\n",
    "a = (1, 2, 3)\n",
    "\n",
    "# replicate 3 times\n",
    "rep = a * 3\n",
    "print(rep)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 123,
   "id": "5598c68a-40d1-455f-8d16-4aedf1368d6b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "tuple"
      ]
     },
     "execution_count": 123,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "name = ('khursheed',)\n",
    "type(name)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 124,
   "id": "d45f3c9c-08da-4134-b5aa-eb2512200197",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('fruits', 'bread', 'veggies', ('kiran', 'khursheed'), 'meat', 'spices', 'burger')\n"
     ]
    },
    {
     "ename": "ValueError",
     "evalue": "tuple.index(x): x not in tuple",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mValueError\u001b[0m                                Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[124], line 5\u001b[0m\n\u001b[1;32m      3\u001b[0m food\u001b[38;5;241m=\u001b[39mfood_items1\u001b[38;5;241m+\u001b[39m food_items2\n\u001b[1;32m      4\u001b[0m \u001b[38;5;28mprint\u001b[39m(food)\n\u001b[0;32m----> 5\u001b[0m \u001b[38;5;28mprint\u001b[39m(food_items1\u001b[38;5;241m.\u001b[39mindex((\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mkiran\u001b[39m\u001b[38;5;124m'\u001b[39m,(\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mkhursheed\u001b[39m\u001b[38;5;124m'\u001b[39m,))))\n\u001b[1;32m      6\u001b[0m \u001b[38;5;28mprint\u001b[39m(\n\u001b[1;32m      7\u001b[0m     food[ food\u001b[38;5;241m.\u001b[39mindex((\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mkiran\u001b[39m\u001b[38;5;124m'\u001b[39m, (\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mkhursheed\u001b[39m\u001b[38;5;124m'\u001b[39m,))) ]   \u001b[38;5;66;03m# ('kiran', ('khursheed'))\u001b[39;00m\n\u001b[1;32m      8\u001b[0m                                              \u001b[38;5;66;03m# ('khursheed',)\u001b[39;00m\n\u001b[1;32m      9\u001b[0m         \u001b[38;5;241m.\u001b[39mindex(\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mkhursheed\u001b[39m\u001b[38;5;124m'\u001b[39m)                       \u001b[38;5;66;03m#  0\u001b[39;00m\n\u001b[1;32m     10\u001b[0m )\n\u001b[1;32m     11\u001b[0m \u001b[38;5;28mprint\u001b[39m(\n\u001b[1;32m     12\u001b[0m     food[ food\u001b[38;5;241m.\u001b[39mindex((\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mveggies\u001b[39m\u001b[38;5;124m'\u001b[39m)) ]   \u001b[38;5;66;03m# ('kiran', ('khursheed'))\u001b[39;00m\n\u001b[1;32m     13\u001b[0m                                              \u001b[38;5;66;03m# ('khursheed',)\u001b[39;00m\n\u001b[1;32m     14\u001b[0m         \u001b[38;5;241m.\u001b[39mindex(\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mveggies\u001b[39m\u001b[38;5;124m'\u001b[39m)                       \u001b[38;5;66;03m#  0\u001b[39;00m\n\u001b[1;32m     15\u001b[0m )\n",
      "\u001b[0;31mValueError\u001b[0m: tuple.index(x): x not in tuple"
     ]
    }
   ],
   "source": [
    "food_items1 =('fruits' ,'bread' , 'veggies',('kiran',('khursheed')))\n",
    "food_items2 =('meat', 'spices', 'burger')\n",
    "food=food_items1+ food_items2\n",
    "print(food)\n",
    "print(food_items1.index(('kiran',('khursheed',))))\n",
    "print(\n",
    "    food[ food.index(('kiran', ('khursheed',))) ]   # ('kiran', ('khursheed'))\n",
    "                                             # ('khursheed',)\n",
    "        .index('khursheed')                       #  0\n",
    ")\n",
    "print(\n",
    "    food[ food.index(('veggies,')) ]   # ('kiran', ('khursheed'))\n",
    "                                             # ('khursheed',)\n",
    "        .index('veggies')                       #  0\n",
    ")\n",
    "\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 130,
   "id": "57caf6be-8017-4e1f-ba79-275390581e74",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('fruits', 'bread', 'veggies', ('kiran', 'khursheed'), 'meat', 'spices', 'burger')\n",
      "3\n",
      "1\n",
      "2\n"
     ]
    }
   ],
   "source": [
    "food_items1 = ('fruits', 'bread', 'veggies', ('kiran', ('khursheed')))\n",
    "food_items2 = ('meat', 'spices', 'burger')\n",
    "food = food_items1 + food_items2\n",
    "\n",
    "print(food)\n",
    "\n",
    "print(food_items1.index(('kiran', ('khursheed'))))\n",
    "\n",
    "# index of 'khursheed' inside the nested tuple\n",
    "print(\n",
    "    food[ food.index(('kiran', ('khursheed'))) ].index('khursheed')\n",
    ")\n",
    "\n",
    "# index of 'veggies' in the combined tuple\n",
    "print(\n",
    "    food.index('veggies')\n",
    ")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 140,
   "id": "369c2f5a-21a6-45db-a0cf-496966244b78",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('fruits', 'bread', 'veggies', ('kiran', ('khursheed',)), 'meat', 'spices', 'burger')\n",
      "3\n",
      "0\n",
      "2\n"
     ]
    }
   ],
   "source": [
    "food_items1 = ('fruits', 'bread', 'veggies', ('kiran', ('khursheed',)))  #  comma after 'khursheed'\n",
    "food_items2 = ('meat', 'spices', 'burger')\n",
    "food = food_items1 + food_items2\n",
    "\n",
    "print(food)  \n",
    "\n",
    "print(food_items1.index(('kiran', ('khursheed',))))  # index of nested tuple\n",
    "print(\n",
    "    food[food.index(('kiran', ('khursheed',)))][1].index('khursheed')\n",
    ")\n",
    "\n",
    "print(\n",
    "    food.index('veggies')\n",
    ")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 144,
   "id": "6b6400ed-3f72-4e69-8097-4b7d3e49be12",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "original : (5, 2, 9, 1)\n",
      "ascending sort: [1, 2, 5, 9]\n",
      "descending sort: [9, 5, 2, 1]\n"
     ]
    }
   ],
   "source": [
    "t1 = (5, 2, 9, 1)\n",
    "\n",
    "# sorted() returns a list\n",
    "print(\"original :\",t1)\n",
    "\n",
    "list1 = sorted(t1)\n",
    "list2 = sorted(t1,reverse=True) # reverse True for ascending \n",
    "\n",
    "print(\"ascending sort:\",list1)\n",
    "print(\"descending sort:\",list2)\n",
    " t2 =('ccc','aaa','d'\n",
    "\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 145,
   "id": "325524ba-3b83-4bd2-ac43-31b4c94a1c25",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('e', 'a', 'i', 'r')\n"
     ]
    }
   ],
   "source": [
    "\n",
    "var = ('apple', 'banana', 'kiwi', 'pear')\n",
    "\n",
    "\n",
    "def last_chars(tup):\n",
    "    \n",
    "    return tuple(item[-1] for item in tup)   \n",
    "result = last_chars(var)\n",
    "print(result)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 146,
   "id": "751bd842-9f1d-4b9d-a905-4e0efb8d78d3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "('z', 'a', 's', 'n')\n"
     ]
    }
   ],
   "source": [
    "var = ('abcz', 'xyza', 'bas', 'kiran')\n",
    "('xyza','kiran' 'bas' 'abcz')\n",
    "\n",
    "\n",
    "def last_chars(tup):\n",
    "    \n",
    "    return tuple(item[-1] for item in tup)   \n",
    "result = last_chars(var)\n",
    "print(result)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 152,
   "id": "d9e447e7-a974-444e-bae2-5e206be40a03",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['xyza', 'kiran', 'bas', 'abcz']\n"
     ]
    }
   ],
   "source": [
    "var = ('abcz', 'xyza', 'bas', 'kiran')\n",
    "\n",
    "def sort_by_last_char(s):\n",
    "    \n",
    "    return s[-1]\n",
    "\n",
    "result = sort_by_last_char(var)\n",
    "print(sorted(var,key=sort_by_last_char))\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "33a71a16-53d2-4eb3-9c41-7a5c19f43160",
   "metadata": {},
   "outputs": [],
   "source": [
    "\n",
    "int_set = {1, 2, 3}\n",
    "\n",
    "\n",
    "float_set = {1.1, 2.5, 3.14}\n",
    "\n",
    "\n",
    "bool_set = {True, False}\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "21783c82-d7af-441a-a0fe-67fa5321dd6f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "{3.8, 3.7, 6.5, 7.95}\n"
     ]
    }
   ],
   "source": [
    "s2 ={3.7,6.5,3.8,7.95}\n",
    "s2 = set([3.7,6.5,3.8,7.95])\n",
    "print(s2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f6f278a2-5e6d-45cc-a00a-bf161d24af0f",
   "metadata": {},
   "outputs": [],
   "source": [
    "s3={\"hello\", \"this\", \"f \", \"good\", \"show\"}\n",
    "s3=set([\"hello\", \"this\", \"f \",\"good\" , \"show\"]}\n",
    "       print(s3)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "0cb1e244-8b85-4cfb-8325-7e66808f0b4d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "set()\n",
      "<class 'dict'>\n"
     ]
    }
   ],
   "source": [
    "s9={}\n",
    "s5 = set()\n",
    "s5=set([])\n",
    "print(s5)\n",
    "print (type(s9))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "26291029-b193-4230-adff-cb989eb28a52",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "List: [2, 4, 5, 6, 8, 7, 3.4, 3, 2.1]\n",
      "List covered to my set: {2, 3.4, 4, 5, 6, 7, 8, 3, 2.1}\n"
     ]
    }
   ],
   "source": [
    "mylist=[2,4,5,6,8,7,3.4,3,2.1]\n",
    "print(\"\\nList:\",mylist)\n",
    "myset=set(mylist)\n",
    "print (\"List covered to my set:\",myset)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "5f725ff4-3b8e-4f39-ab0f-a9206d090917",
   "metadata": {},
   "outputs": [
    {
     "ename": "TypeError",
     "evalue": "unhashable type: 'set'",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mTypeError\u001b[0m                                 Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[13], line 1\u001b[0m\n\u001b[0;32m----> 1\u001b[0m s1 \u001b[38;5;241m=\u001b[39m{\u001b[38;5;124m\"\u001b[39m\u001b[38;5;124mkiran\u001b[39m\u001b[38;5;124m\"\u001b[39m,\u001b[38;5;241m30\u001b[39m,\u001b[38;5;241m5.5\u001b[39m,{\u001b[38;5;241m10\u001b[39m,\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mhrm\u001b[39m\u001b[38;5;124m'\u001b[39m}}\n",
      "\u001b[0;31mTypeError\u001b[0m: unhashable type: 'set'"
     ]
    }
   ],
   "source": [
    "s1 ={\"kiran\",30,5.5,{10,'hrm'}}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "d8a91f19-b8a4-4ab9-b17f-db0ccbd281c5",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "{'with', 'learning', 'fun', 'is', 'kiran'}\n",
      "with learning fun is kiran\n"
     ]
    }
   ],
   "source": [
    "myset=set(['learning','is','fun','with','kiran'])\n",
    "print(myset)\n",
    "a,b,c,d,e =myset\n",
    "print (a,b,c,d,e)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "f2068c11-d439-4638-8f01-c83bd7720049",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "{'with', 'learning', 'fun', 'is', 'kiran'}\n",
      "<class 'set'>\n"
     ]
    }
   ],
   "source": [
    "t1=a,b,c,d,e\n",
    "set2=set(t1)\n",
    "print (set2)\n",
    "print (type(set2))\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0077b203-abf4-4ee7-84ef-32559597c64e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
