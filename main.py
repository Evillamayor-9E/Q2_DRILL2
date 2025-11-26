from pyscript import display # pyright: ignore[reportMissingImports]

weather = {
    'Location' : 'Manila',
    'Temperature' : '32',
    'Humidity' : '78',
    'Condition' : 'Sunny'
}

display(weather['Temperature'], target='output')
weather['Condition'] = 'Cloudy'
weather['heat index'] = '38'
display(weather, target='output')
