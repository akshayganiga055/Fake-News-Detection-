#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
sns.set_style("whitegrid")


# In[5]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\heart.csv")
df.head()


# In[8]:


df.shape


# In[9]:


df.describe()


# In[10]:


df.info()


# In[11]:


df.isnull().sum()


# In[14]:


plt.figure(figsize=(8,5))
sns.histplot(df['age'])
sns.xlabel="age"


# In[21]:


plt.figure(figsize=(8,5))
sns.countplot(x=df['trestbps'])
plt.title("Max heart rte vs disease")
plt.xlabel("Heart disease (0=no 1=yes)")
plt.ylabel("Max heart Rate")
plt.show()


# In[20]:


plt.figure(figsize=(8,5))

sns.boxplot(x='trestbps',y='exang',data=df)
plt.title("Max heart rte vs disease")
plt.xlabel("Heart disease (0=no 1=yes)")
plt.ylabel("Max heart Rate")
plt.show()


# In[23]:


sns.boxplot(data=df,x="target",y="thalach")
plt.title("Max heart rte vs disease")
plt.xlabel("Heart disease (0=no 1=yes)")
plt.ylabel("Max heart Rate")
plt.show()


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




