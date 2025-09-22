#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd


# In[2]:


df = pd.read_csv("SalesData.csv")
df


# In[3]:


df.head(10)


# In[4]:


df.info()


# In[6]:


df.isnull().sum()


# In[7]:


# Replace missing value in age column by mean value


# In[8]:


df["Age"].fillna(df["Age"].mean(),inplace=True)


# In[9]:


df.isnull().sum()


# In[10]:


# Replace missing value from sales column with 0


# In[11]:


df["Sales"].fillna(0,inplace=True)


# In[12]:


df.isnull().sum()


# In[13]:


df[df.duplicated()]


# In[14]:


# Remove duplicates


# In[15]:


df.drop_duplicates(inplace=True)


# In[16]:


df


# In[17]:


df["Gender"] = df["Gender"].str.lower().map({
    "male":"Male","m":"Male",
    "female":"Female","f":"Female"
})


# In[18]:


df


# In[19]:


df["Country"] = df["Country"].str.lower().replace({
    'united states': 'usa',
    'india': 'india',
    'china': 'china'
}).str.title()


# In[20]:


df


# In[21]:


df["Age"] = df["Age"].astype("int")


# In[22]:


df


# In[24]:


df["Order_Date"] = pd.to_datetime(df["Order_Date"],dayfirst=True)


# In[25]:


df


# In[26]:


df.info()


# In[ ]:




