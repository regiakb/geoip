#!/usr/bin/env python

import requests
import sys
import csv

if len(sys.argv) < 2:
    sys.stderr.write('How to use = python3 geoip.py IP.csv\n')
    exit(1)

# open csv object
with open(sys.argv[1]) as file:
  # read values of each row({header : value})
  reader = csv.DictReader(file)
  data = {}
  for row in reader:
    for header, value in row.items():
      try:
        data[header].append(value)
      except KeyError:
        data[header] = [value]

# ips = name of column of csv
ip = data['IP Address']

def get_ip_country(ip):
    try:
        response = requests.get('https://api.ipquery.io/{}?format=json'.format(ip), timeout=10)
    except requests.RequestException as e:
        sys.stderr.write('Request failed for IP {}: {}\n'.format(ip, e))
        return False

    if response.status_code != 200:
        sys.stderr.write('No information of IP {} - Skipping.\n'.format(ip))
        return False

    info = response.json()
    location = info.get('location', {})
    country_name = location.get('country')
    country_code = location.get('country_code')

    if not country_name:
        sys.stderr.write('It is not possible to retrieve information from IP {} \n'.format(ip))
        return False

    return {
        'country_name': country_name,
        'country_code': country_code
    }

ip_list = list(ip)

#results
for ip in ip_list:
    result = get_ip_country(ip)
    if result:
        print(ip, ";", result['country_name'], "\n")

