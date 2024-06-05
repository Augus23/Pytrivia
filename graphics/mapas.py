import folium

def definir_color(num):
    """ Esta..."""
    match num:
        case 1:
            return 'blue'
        case 2:
            return 'green'
        case 3:
            return 'red'

def add_marker(row, option):
    color = definir_color(row['elevation_name'])
    if row['elevation_name'] in option:
        folium.Marker(
        [row['latitude_deg'], row['longitude_deg']],
        popup=row['name'],
        icon=folium.Icon(color=color)
        ).add_to(m)

def add_marker(row, option):
    color = definir_color(row['elevation_name'])
    if row['elevation_name'] in option:
        folium.Marker(
        [row['latitude_deg'], row['longitude_deg']],
        popup=row['name'],
        icon=folium.Icon(color=color)
        ).add_to(m)
        
def add_marker(row, option):
    color = definir_color(row[3])
    if row[3] in option:
        folium.Marker(
        [row[1], row[2]],
        popup=row[0],
        icon=folium.Icon(color=color)
        ).add_to(mapa)
 