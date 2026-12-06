#!/usr/bin/env python
# coding: utf-8
import os
import requests
import time
from getpass import getpass
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
import re
from functools import lru_cache
import csv
from urllib.parse import parse_qs, unquote, urlparse

class parseUrl:
    def __init__(self, *args):
        if len(args) == 1:
            self.site = args[0].site
            self.conf = args[0].conf_prefix
            self.cachedir = args[0].cachedir
        elif len(args) == 2:
            yr = args[1]
            self.site = args[0].site
            self.conf = args[0].conf_prefix + yr
            self.cachedir = args[0].cachedir
        
        if re.search('ICLR',self.conf):
            self.setICLRop()
        elif re.search('CoRL',self.conf):
            self.setCoRLop()
        elif re.search('NeurIPS',self.conf):
            self.setNeurIPSop()
        elif re.search('ICML',self.conf):
            self.setICMLop()
        
        self.sltime = 30

    def egcap(self):
        capabilities = {
            "browserName": "MicrosoftEdge",
            "ms:edgeOptions": {
                "args": ["--headless"]
            }
        }
        return capabilities

    def setNeurIPSop(self):
        options = {
            '2021': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'oral-presentations', 'posterpt': 'poster-presentations', 'slpt': 'spotlight-presentations'},
            '2022': {'oralheld': True, 'slheld': False, 'posterheld': False, 'oralpt': 'accepted-papers', 'posterpt': '', 'slpt': ''},
            '2023': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'},
            '2024': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'},
            '2025': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'},
            '2026': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'}
        }
        yr = re.search(r'\d{4}',self.conf).group()
        if yr in options:
            self.__dict__.update(options[yr])

    def setICLRop(self):
        options = {
            '2018': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accepted-oral-papers', 'posterpt': 'accepted-poster-papers', 'slpt': ''},
            '2019': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'oral-presentations', 'posterpt': 'poster-presentations', 'slpt': ''},
            '2020': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'oral-presentations', 'posterpt': 'poster-presentations', 'slpt': 'spotlight-presentations'},
            '2021': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'oral-presentations', 'posterpt': 'poster-presentations', 'slpt': 'spotlight-presentations'},
            '2022': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'oral-submissions', 'posterpt': 'poster-submissions', 'slpt': 'spotlight-submissions'},
            '2023': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'notable-top-5-', 'posterpt': 'poster', 'slpt': 'notable-top-25-'},
            '2024': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'},
            '2025': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'},
            '2026': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': ''}
        }
        yr = re.search(r'\d{4}',self.conf).group()
        if yr in options:
            self.__dict__.update(options[yr])

    def setCoRLop(self):
        yr = re.search(r'\d{4}',self.conf).group()
        options = {
            '2021': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accept--oral-', 'posterpt': 'accept--poster-', 'slpt': '-'},
            '2022': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accept--oral-', 'posterpt': 'accept--poster-', 'slpt': '-'},
            '2023': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accept--oral-', 'posterpt': 'accept--poster-', 'slpt': '-'},
            '2024': {'oralheld': True, 'slheld': False, 'posterheld': False, 'oralpt': 'accept', 'posterpt': '-', 'slpt': '-'}
        }
        if yr in options:
            self.__dict__.update(options[yr])

    def setICMLop(self):
        options = {
            '2023': {'oralheld': True, 'slheld': False, 'posterheld': True, 'oralpt': 'accept-oral-poster', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight-poster'},
            '2024': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight-poster'},
            '2025': {'oralheld': True, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight-poster'},
            '2026': {'oralheld': False, 'slheld': True, 'posterheld': True, 'oralpt': 'accept-oral', 'posterpt': 'accept-poster', 'slpt': 'accept-spotlight'}
        }
        yr = re.search(r'\d{4}',self.conf).group()
        if yr in options:
            self.__dict__.update(options[yr])
    def selenium_sub(self,url,pt):
        
        print(url)
        try:
            bs = []
            option = Options()
            #option.add_argument("--headless") # headless mode
            service = Service('./msedgedriver')
            driver = webdriver.Edge(service = service, options = option)
            driver.get(url)
            time.sleep(self.sltime)
            
            soup = BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser')
            #fname = re.sub(r'[\:\/\?]','-',url) + '.txt'
            #with open(fname, mode='w') as f:
            #    f.write(str(soup.prettify()))
            bs.append(soup)
            a_item = driver.find_element(By.CSS_SELECTOR, ("div[id="+pt+"]"))
            elems = a_item.find_elements(By.TAG_NAME, ("nav"))

            if len(elems) != 0:
                a_item = elems[0]
                try:
                    a_items = a_item.find_elements(By.CLASS_NAME, ("right-arrow"))
                    max_page = int(a_items[1].get_attribute("data-page-number"))
                    print(max_page,' pages')
                    print(end='#')
                    for ii in range(1,max_page):
                        print(end='#')
                        a_item = driver.find_element(By.CSS_SELECTOR, ("div[id="+pt+"]"))
                        a_item = a_item.find_element(By.TAG_NAME, ("nav"))
                        a_item = a_item.find_element(By.LINK_TEXT, str(ii+1))
                        a_item.click()
                        time.sleep(self.sltime)
                        bs.append(BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser'))
                    print('\n')
                except:
                    a_items = a_item.find_elements(By.TAG_NAME, ("a"))
                    ii = 1
                    max_page = 1
                    while 1:
                        for it in a_items:
                            try:
                                pn = int(it.text)
                                if pn > max_page:
                                    max_page = pn
                            except:
                                pass
                        #print(end='#')
                        print(r'{0}/{1}'.format(ii,max_page))
                        if ii == max_page:
                            break
                        a_item = driver.find_element(By.CSS_SELECTOR, ("div[id="+pt+"]"))
                        a_item = a_item.find_element(By.TAG_NAME, ("nav"))
                        a_item = a_item.find_element(By.LINK_TEXT, str(ii+1))
                        a_item.click()
                        time.sleep(self.sltime)
                        bs.append(BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser'))
                        a_item = driver.find_element(By.CSS_SELECTOR, ("div[id="+pt+"]"))
                        elems = a_item.find_elements(By.TAG_NAME, ("nav"))
                        a_item = elems[0]
                        a_items = a_item.find_elements(By.TAG_NAME, ("a"))
                        ii += 1

        except WebDriverException as e:
            print("Error: ",e)

        finally:
            driver.quit()
        
        return bs

    def selenium(self):
        bs, bs_oral, bs_sl, bs_poster = None, None, None, None
        sltime = self.sltime
        fname = self.cachedir + r"/" + re.sub(r"[\:\/\.]",r"_",self.url) + ".txt"

        option = Options()
        #option.add_argument("--headless") # headless mode
        service = Service('./msedgedriver')
        driver = webdriver.Edge(service=service, options=option) # locate appropriate webdriver in the executable-file directory

        if re.search("ICLR|CoRL|NeurIPS|ICML",self.conf):
            oralheld, slheld, posterheld = (self.oralheld, self.slheld, self.posterheld)
            oralpt, slpt, posterpt = (self.oralpt, self.slpt, self.posterpt)

            yr = re.search(r'\d{4}',self.url)
            if int(yr[0]) >= 2023:
                url_oral, url_sl, url_poster = tuple(self.url + '#tab-' + s for s in (oralpt, slpt, posterpt))
            else:
                url_oral, url_sl, url_poster = tuple(self.url + '#' + s for s in (oralpt, slpt, posterpt))

            if oralheld:
                bs_oral = self.selenium_sub(url_oral,oralpt)
            if slheld:
                bs_sl = self.selenium_sub(url_sl,slpt)
            if posterheld:
                bs_poster = self.selenium_sub(url_poster,posterpt)
        else:
            try:
                if os.path.isfile(fname):
                    with open(fname, encoding='utf-8') as f:
                        bs = BeautifulSoup(f.read(), 'html.parser')
                else:
                    driver.get(self.url)
                    time.sleep(sltime)
                    bs = BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser')
                    with open(fname, mode='w') as f:
                        f.write(str(bs.prettify()))
            except WebDriverException as e:
                print("Error: ",e)
            finally:
                driver.quit()

        return bs, bs_oral, bs_poster, bs_sl
            
    @lru_cache(maxsize=128)
    def beautifulsoup(self,url):
        try:
            response = requests.get(url)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print("Error: ",e)
            return None

        return BeautifulSoup(response.text, 'html.parser')
    
    def parseCVFsite(self,url):
        normal = False
        author, title = [], []
        
        print(url)
        bs = self.beautifulsoup(url)
        titles = bs.find_all('dt',{'class':'ptitle'})
        ddlines = bs.find_all('dd')

        ii = 0
        for line in ddlines:
            authors = line.find_all('form')
            if authors:
                aut = []
                for au in authors:
                    au = re.sub(r'^[\t\s]*$','',au.get_text())
                    au = re.sub(r'\n','',au)
                    if au != '':
                        au = re.sub(r'\s*,\s*','',au)
                        aut.append(re.sub(r'^\s','',au))
                author.append(aut)
                try:
                    title.append(titles[ii].get_text())
                    ii += 1
                except:
                    print(f'failed:{line}')
                    print(titles[ii-1].get_text())
        normal = True
        return normal, author, title

    def parseCVF(self): 
        normal = False
        author, title = [], [] 
        
        rootsite = self.site + self.conf
        
        print(rootsite)
        bs = self.beautifulsoup(rootsite)
        links = bs.find_all('a')
        
        allpageFound = 0
        indpageFound = 0
        for link in links:
            linksite = link.get('href')
            if re.search('all$',str(linksite)):
                allpageFound = 1
                targetsite = self.site + linksite
                normal, author, title = self.parseCVFsite(targetsite)
                return normal, author, title
        
        if not allpageFound: 
            print("Error: no all link found")
            for link in links:
                linksite = link.get('href')
    
                if re.search('20[0-2][0-9]-[01][0-9]-[0-3][0-9]',str(linksite)):
                    indpageFound = 1
                    targetsite = self.site + linksite
                    normal, author_tmp, title_tmp = self.parseCVFsite(targetsite)
                    if normal > 0:
                        author=author+author_tmp
                        title=title+title_tmp
                    else:
                        return normal, author, title
            if indpageFound:
                return normal, author, title
            else:
                normal, author, title = self.parseCVFsite(rootsite)
                return normal, author, title

    def parsePapercept(self,url):
        normal = False
        author, title = [], [] 
        
        print(url)
        bs = self.beautifulsoup(url)

        ttlidx = 1
        
        sects = bs.find_all('tr',{'class':'pHdr'})
        for sect in sects:
            session = sect.find('a').get_text()
            if re.search("(MoB-PO)|(TuC-PO)",session):
                continue
            elif re.search("(MoAmPo)|(MoPmPo)|(TuAmPo)|(TuPmPo)|(WeAmPo)|(WePmPo)",session):
                continue
            elif re.search("(TuPS)|(WePS)",session):
                continue
            elif re.search("(MoAIP)|(MoBIP)|(TuAIP)|(TuBIP)|(WeAIP)|(WeBIP)|(MoSP)|(MoPL)|(TuSP)|(TuPL)|(WeSP)|(WePL)",session):
                continue
            sect = sect.next_sibling
            sect = sect.next_sibling
            sp = sect.find('span',{'class':'pTtl'})
            try:
                ttl = sp.find('a').get_text()
            except:
                continue
                
            ttl = re.sub(r'\s\(.+','',ttl)
            ttlidx += 1
            title.append(ttl)
            
            sect = sect.next_sibling
            sect = sect.next_sibling
            sect = sect.next_sibling
            sect = sect.next_sibling
            
            authors = []
            while 1:
                try:
                    au = sect.find('a').get_text()
                except:
                    break
                if sect.find('div'): 
                    break
                if au != 'None':
                    au = re.sub(r'^(.+?), (.+?)$',r'\2 \1',au)
                    authors.append(au)
                else:
                    break
                sect = sect.next_sibling
                sect = sect.next_sibling
                
            author.append(authors) 
        
        normal = True
        return normal, author, title
    
    def IEEERAS(self,url):
        normal = False
        author, title = [], [] 

        maxpages = 1000
        for ii in range(1,maxpages):
            #url = 'https://ieeexplore.ieee.org/xpl/conhome/9811522/proceeding?isnumber=9811357&sortType=vol-only-seq&pageNumber='

            turl=f'{url}{ii}'
            fname = re.sub(r"[\:\/\.]","_",turl) + ".txt"
            print(turl)
            bs = self.selenium(turl,fname)
            noresult = bs.find_all('li',{'class':'article-list-item no-results'})
            if noresult:
                break
            
            blks = bs.find_all('div',{'class':'col result-item-align px-3'})
            for blk in blks:
                aublk = blk.find('p',{'class':'author text-base-md-lh'})
                if aublk:
                    ttl = re.sub(r'^\s+|[\n\t]','',blk.find('h2').get_text())
                    ttl = re.sub(r'\s*$','',ttl)
                    authors = aublk.get_text().strip()
                    authors = re.sub(r'\s+;\s+',',',authors)
                    author.append(re.split(',',authors))
                    title.append(ttl)
        
        normal = True

        return normal, author, title
 
    def parseACL(self,url):
        normal = False
        author, title = [], [] 

        #fname = re.sub("[\:\/\.]","_",url) + ".txt"
        #url = self.site
        print(url)
        bs = self.beautifulsoup(url)
        
        blks = bs.find_all('span',{'class':"d-block"})

        ii = 0
        for blk in blks:
            ii += 1
            if ii < 2:
                continue
            ttl = blk.find('a',{'class':'align-middle'}).get_text().strip()
            if ttl == 'pdf':
                continue
            aublks = blk.find_all('a')
            authors = []
            jj = 0
            for aublk in aublks:
                jj += 1
                if jj == 0:
                    continue
                au = aublk.get_text().strip()
                authors.append(au)
            title.append(ttl)
            author.append(authors)

        #with open(fname, mode='w') as f:
        #    f.write(str(bs.prettify()))
        
        normal = True
        return normal, author, title

    def parsePMLR(self, url, classifications=None):
        """Parse PMLR papers, retaining unverified presentation types as unknown.

        The six-tuple return is backward compatible; unknown papers are included
        in titles/authors but counted separately in pmlr_unknown_count.
        Optional classifications maps exact PMLR paper URLs to dictionaries
        containing category (oral/poster) and source_url (verification evidence).
        Oral wins when the same paper occurs in both Oral and Poster sections.
        """
        self.pmlr_rows = []
        self.pmlr_error = None
        self.pmlr_duplicate_count = 0
        self.pmlr_unknown_count = 0
        self.pmlr_source_record_count = 0
        try:
            parsed_url = urlparse(url)
            if (parsed_url.scheme != 'https' or
                    parsed_url.netloc != 'proceedings.mlr.press' or
                    not re.fullmatch(r'/v\d+/?', parsed_url.path)):
                raise ValueError('Expected https://proceedings.mlr.press/v<volume>/')
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            header = soup.find('h2')
            header_text = header.get_text(' ', strip=True) if header else ''
            year = re.search(r'\d{4}', self.conf)
            if self.conf.lower().startswith('corl'):
                if (not year or int(year.group()) < 2017 or
                        'Conference on Robot Learning' not in header_text or
                        not re.search(r'\b' + year.group() + r'\b', header_text)):
                    raise ValueError('PMLR volume does not match the requested CoRL year (2017+)')
            rows_by_url = {}
            duplicates = 0
            papers = soup.select('div.paper')
            if not papers:
                raise ValueError('No PMLR paper records found')
            for paper in papers:
                section = paper.find_previous('h3')
                section_label = section.get_text(' ', strip=True) if section else ''
                category = section_label.casefold()
                if category not in ('oral', 'poster'):
                    category = 'unknown'
                title_node = paper.select_one('.title')
                author_node = paper.select_one('.authors')
                title = ' '.join(title_node.get_text(' ', strip=True).split()) if title_node else ''
                authors = [a.strip() for a in author_node.get_text(' ', strip=True).split(',')] if author_node else []
                links = {a.get_text(' ', strip=True).casefold(): requests.compat.urljoin(url, a['href'])
                         for a in paper.select('p.links a[href]')}
                paper_url = links.get('abs', '')
                pdf_url = links.get('download pdf', '')
                if not title or not authors or not all(authors) or not paper_url or not pdf_url:
                    raise ValueError('Incomplete PMLR paper record: ' + title)
                if paper_url in rows_by_url:
                    row = rows_by_url[paper_url]
                    if title != row['title'] or authors != row['authors']:
                        raise ValueError('Conflicting duplicate PMLR record: ' + paper_url)
                    duplicates += 1
                    if {'unknown': 0, 'poster': 1, 'oral': 2}[category] > {'unknown': 0, 'poster': 1, 'oral': 2}[row['presentation_category']]:
                        row['presentation_category'] = category
                        row['presentation_type'] = category
                        row['classification_source'] = url
                    if section_label and section_label not in row['sessions']:
                        row['sessions'].append(section_label)
                    continue
                openreview_url = links.get('openreview', '')
                forum = parse_qs(urlparse(openreview_url).query).get('id', [''])[0]
                rows_by_url[paper_url] = {
                    'paper_number': parsed_url.path.strip('/') + '/' + paper_url.rsplit('/', 1)[-1].removesuffix('.html'),
                    'forum': forum, 'title': title, 'authors': authors,
                    'author_ids': [], 'affiliations': [''] * len(authors),
                    'venue': self.conf, 'presentation_type': category,
                    'presentation_category': category, 'sessions': [section_label] if section_label else [],
                    'classification_source': url if category != 'unknown' else '',
                    'paper_url': paper_url, 'paper_pdf_url': pdf_url,
                    'openreview_url': openreview_url, 'source_url': url,
                }
            rows = list(rows_by_url.values())
            classifications = classifications or {}
            unmatched = set(classifications) - rows_by_url.keys()
            if unmatched:
                raise ValueError('Classification URLs not found in this volume: ' + str(sorted(unmatched)))
            for paper_url, evidence in classifications.items():
                category = evidence.get('category')
                source = str(evidence.get('source_url', '')).strip()
                if category not in ('oral', 'poster') or urlparse(source).scheme not in ('https', 'http') or not urlparse(source).netloc:
                    raise ValueError('Classification requires oral/poster and a source URL: ' + paper_url)
                row = rows_by_url[paper_url]
                if row['presentation_category'] not in ('unknown', category):
                    raise ValueError('Classification conflicts with PMLR: ' + paper_url)
                row['presentation_category'] = row['presentation_type'] = category
                row['classification_source'] = source
            numoral = sum(row['presentation_category'] == 'oral' for row in rows)
            numposter = sum(row['presentation_category'] == 'poster' for row in rows)
            self.pmlr_unknown_count = sum(row['presentation_category'] == 'unknown' for row in rows)
            self.pmlr_rows = rows
            self.pmlr_duplicate_count = duplicates
            self.pmlr_source_record_count = len(papers)
            return True, [r['authors'] for r in rows], [r['title'] for r in rows], numoral, 0, numposter
        except Exception as exc:
            self.pmlr_error = str(exc)
            print('PMLR parsing failed:', exc)
            return -1, [], [], 0, 0, 0

    def parseOpenReview(self, url):
        """Parse public OpenReview submissions via API v1 or v2.

        Return:
            (normal, authors_per_paper, titles, numoral, numspotlight, numposter)

        Detailed rows are kept in self.openreview_rows.
        """
        normal = -1
        title_list, author_list = [], []
        numoral = numsl = numposter = 0
        self.openreview_rows = []
        self.openreview_excluded_count = 0

        try:
            query = parse_qs(urlparse(url).query)
            venue_id = unquote(query.get('id', [''])[0]).strip().rstrip('/')
            if not venue_id:
                raise ValueError(
                    'OpenReview group URL must include ?id=<venue ID>'
                )

            legacy_neurips = venue_id in {
                'NeurIPS.cc/2021/Conference', 'NeurIPS.cc/2022/Conference',
            }
            if legacy_neurips:
                note_query = {
                    'invitation': venue_id + '/-/Blind_Submission',
                    'details': 'directReplies,original',
                }
                client_attr = '_openreview_v1_client'
            else:
                note_query = {'invitation': venue_id + '/-/Submission'}
                client_attr = '_openreview_client'
            year_match = re.search(r'\d{4}', venue_id)
            conference_name = re.sub(r'\d{4}$', '', self.conf).strip().lower()
            submitted_label = (
                'submitted to ' + conference_name + ' ' +
                (year_match.group() if year_match else '')
            )

            try:
                import openreview
            except ImportError as exc:
                raise RuntimeError(
                    'openreview-py is required; '
                    'install it with: pip install openreview-py'
                ) from exc

            def openreview_credentials():
                """Read credentials once; keep them only in this Python process."""
                if not hasattr(parseUrl, '_openreview_credentials'):
                    username = os.environ.get('OPENREVIEW_USERNAME')
                    password = os.environ.get('OPENREVIEW_PASSWORD')

                    if not username:
                        username = input(
                            'OpenReview のメールアドレス: '
                        ).strip()
                    if not password:
                        password = getpass('OpenReview のパスワード: ')

                    if not username or not password:
                        raise ValueError(
                            'OpenReview のメールアドレスとパスワードが必要です'
                        )

                    parseUrl._openreview_credentials = (username, password)

                return parseUrl._openreview_credentials

            def new_openreview_client():
                """Log in and obtain a new API token."""
                username, password = openreview_credentials()
                if legacy_neurips:
                    return openreview.Client(
                        baseurl='https://api.openreview.net',
                        username=username,
                        password=password,
                        tokenExpiresIn=7 * 24 * 60 * 60,
                    )

                return openreview.api.OpenReviewClient(
                    baseurl='https://api2.openreview.net',
                    username=username,
                    password=password,
                    # OpenReview 側で許容される最大値は 1 週間。
                    tokenExpiresIn=7 * 24 * 60 * 60,
                )

            def token_expired(exc):
                """True only for authentication-token expiration / 401 errors."""
                error_text = str(exc)
                return (
                    'TokenExpiredError' in error_text or
                    "'status': 401" in error_text or
                    '"status": 401' in error_text
                )

            # 年をまたいで実行しても、同一プロセスでは同じ client を使う。
            if not hasattr(parseUrl, client_attr):
                setattr(parseUrl, client_attr, new_openreview_client())

            client = getattr(parseUrl, client_attr)

            # 期限切れなら再ログイン後に一度だけ再試行する。
            try:
                notes = client.get_all_notes(**note_query)
            except Exception as exc:
                if not token_expired(exc):
                    raise

                print('OpenReview トークンが期限切れのため再ログインします。')
                client = new_openreview_client()
                setattr(parseUrl, client_attr, client)
                notes = client.get_all_notes(**note_query)

            def field_value(content, field, default=''):
                item = content.get(field, default)
                if isinstance(item, dict) and 'value' in item:
                    return item['value']
                return item

            def as_list(item):
                if item is None:
                    return []
                return item if isinstance(item, list) else [item]

            def category(*labels):
                for label in labels:
                    label = str(label).lower()
                    if 'oral' in label:
                        return 'oral'
                    if 'spotlight' in label:
                        return 'spotlight'
                    if 'poster' in label or 'regular' in label:
                        return 'poster'

                return None

            def legacy_decision(note):
                details = note.details or {}
                for reply in details.get('directReplies', []):
                    invitation_name = reply.get('invitation', '').rsplit('/', 1)[-1]
                    if invitation_name.endswith('Decision'):
                        decision = field_value(reply.get('content', {}), 'decision')
                        if decision:
                            return str(decision).strip().lower()
                return ''

            for note in notes:
                content = note.content
                venue = str(field_value(content, 'venue', '')).strip().lower()
                decision = legacy_decision(note) if legacy_neurips else ''

                # Reject および著者取り下げを除外する。
                accepted = bool(re.match(r'^accept\b', decision))
                if ('retracted by authors' in venue or
                        (decision and not accepted) or
                        (venue == submitted_label and not accepted)):
                    self.openreview_excluded_count += 1
                    continue

                # ICML 2026 の "regular" は poster として扱う。
                paper_category = category(
                    decision, venue, field_value(content, 'presentation_type'),
                )
                if legacy_neurips and paper_category is None:
                    venue_label = f'neurips {year_match.group()}'
                    if accepted or venue == venue_label:
                        # 発表区分のない採択を既存の集計形式に収める。
                        paper_category = 'poster'
                if paper_category is None:
                    continue

                title = field_value(content, 'title', '')
                author_content = content
                if legacy_neurips:
                    blind_authors = as_list(field_value(content, 'authors', []))
                    if not blind_authors or all(
                        str(author).strip().lower() == 'anonymous' for author in blind_authors
                    ):
                        original = (note.details or {}).get('original') or {}
                        author_content = original.get('content', {})
                authors = [
                    str(author)
                    for author in as_list(field_value(author_content, 'authors', []))
                ]

                if not title or not authors:
                    continue

                title = str(title)
                title_list.append(title)
                author_list.append(authors)

                self.openreview_rows.append({
                    'paper_number': getattr(note, 'number', ''),
                    'forum': getattr(note, 'forum', getattr(note, 'id', '')),
                    'title': title,
                    'authors': authors,
                    'author_ids': [
                        str(author_id)
                        for author_id in as_list(
                            field_value(author_content, 'authorids', [])
                        )
                    ],
                    'venue': field_value(content, 'venue', ''),
                    'presentation_type': field_value(
                        content, 'presentation_type', ''
                    ),
                    'sessions': field_value(content, 'sessions', []),
                    'presentation_category': paper_category,
                })

                if paper_category == 'oral':
                    numoral += 1
                elif paper_category == 'spotlight':
                    numsl += 1
                else:
                    numposter += 1

            normal = True
            return normal, author_list, title_list, numoral, numsl, numposter

        except Exception as exc:
            print('OpenReview API parsing failed:', exc)
            return normal, author_list, title_list, numoral, numsl, numposter
    
    def parseNeurIPS2026(self, url='https://neurips.cc/virtual/2026/loc/sydney/papers.html'):
        """Merge all three official virtual venues, including all listed tracks.

        Return (normal, authors, titles, numoral, numspotlight, numposter),
        as parseOpenReview does. On failure return (-1, [], [], 0, 0, 0).
        Detailed records and provenance are in neurips2026_rows/sources.
        The decision is authoritative; eventtype is only a fallback. Poster
        URLs also host spotlight/oral papers. Never deduplicate by uid: the
        official feed reuses some uids for different papers/tracks.
        """
        self.neurips2026_rows = []
        self.neurips2026_sources = []
        self.neurips2026_error = None
        self.neurips2026_counts = {}
        self.neurips2026_duplicate_count = 0
        self.neurips2026_completeness = {}
        try:
            parsed = urlparse(url)
            if (parsed.scheme != 'https' or parsed.netloc != 'neurips.cc' or
                    not re.fullmatch(r'/virtual/2026/loc/(sydney|atlanta|paris)/papers.html', parsed.path)):
                raise ValueError('Expected an official NeurIPS 2026 venue papers URL')

            data_urls = []
            sources = []
            listed_ids = set()
            for location in ('sydney', 'atlanta', 'paris'):
                page_url = f'https://neurips.cc/virtual/2026/loc/{location}/papers.html'
                response = requests.get(page_url, timeout=60)
                response.raise_for_status()
                match = re.search(r'''start\(\s*["']([^"']*neurips-2026-orals-posters\.json)["']''', response.text)
                if not match:
                    raise ValueError('Official paper feed not found: ' + page_url)
                soup = BeautifulSoup(response.text, 'html.parser')
                venue_ids = set()
                for anchor in soup.select('noscript a[href]'):
                    path = urlparse(requests.compat.urljoin(page_url, anchor['href'])).path
                    paper_match = re.fullmatch(r'/virtual/2026/(?:poster|oral|spotlight)/(\d+)', path)
                    if paper_match:
                        venue_ids.add(paper_match.group(1))
                if not venue_ids:
                    raise ValueError('Cannot verify paper-list coverage: ' + page_url)
                listed_ids.update(venue_ids)
                data_url = requests.compat.urljoin(page_url, match.group(1))
                if urlparse(data_url).netloc != 'neurips.cc':
                    raise ValueError('Unexpected paper feed host')
                sources.append({'location': location, 'page_url': page_url, 'data_url': data_url})
                if data_url not in data_urls:
                    data_urls.append(data_url)

            events = []
            fetched = set()
            for data_url in data_urls:
                next_url = data_url
                while next_url:
                    if next_url in fetched:
                        raise ValueError('Repeated feed page: ' + next_url)
                    if urlparse(next_url).netloc != 'neurips.cc':
                        raise ValueError('Unexpected pagination host')
                    fetched.add(next_url)
                    response = requests.get(next_url, timeout=120)
                    response.raise_for_status()
                    data = response.json()
                    if not isinstance(data, dict) or not isinstance(data.get('results'), list):
                        raise ValueError('Unexpected paper feed schema')
                    events.extend(data['results'])
                    next_url = requests.compat.urljoin(next_url, data['next']) if data.get('next') else None

            # A successful JSON response/count is not evidence of coverage:
            # the published feed can repeat IDs while omitting listed papers.
            feed_ids = {str(e.get('id')) for e in events
                        if str(e.get('eventtype') or '').strip().lower()
                        in ('poster', 'oral', 'spotlight')}
            missing_ids = sorted(listed_ids - feed_ids)
            self.neurips2026_sources = sources
            self.neurips2026_completeness = {
                'listed_event_count': len(listed_ids),
                'feed_record_count': len(events),
                'feed_unique_event_count': len(feed_ids),
                'missing_event_ids': missing_ids,
                'complete': not missing_ids,
            }
            if missing_ids:
                raise ValueError(
                    f'Incomplete official feed: {len(missing_ids)} of '
                    f'{len(listed_ids)} listed paper event IDs are missing; '
                    'refusing to report partial acceptance totals')

            # Forum IDs identify papers across poster/oral events and venues.
            # Without one, require both normalized title and complete authors.
            rows, by_key = [], {}
            rank = {'poster': 0, 'spotlight': 1, 'oral': 2}
            duplicates = 0
            for event in events:
                event_type = str(event.get('eventtype') or '').strip().lower()
                if event_type not in rank:
                    continue
                title = str(event.get('name') or '').strip()
                authors = [str(a.get('fullname') or '').strip()
                           for a in (event.get('authors') or [])
                           if isinstance(a, dict) and str(a.get('fullname') or '').strip()]
                if not title or not authors or not all(authors):
                    raise ValueError('Paper missing title/authors: ' + str(event.get('id')))
                decision = str(event.get('decision') or '').strip()
                label = decision.lower()
                category = next((c for c in ('oral', 'spotlight', 'poster')
                                 if re.search(r'\b' + c + r'\b', label)), None)
                classification_basis = 'decision' if category else 'eventtype'
                if category is None:
                    if label and label != 'accept':
                        raise ValueError('Unknown paper decision: ' + decision)
                    category = event_type
                forum = parse_qs(urlparse(str(event.get('paper_url') or event.get('url') or '')).query).get('id', [''])[0]
                identity = ('forum', forum) if forum else (
                    'title_authors', ' '.join(title.casefold().split()),
                    tuple(' '.join(a.casefold().split()) for a in authors))
                session = {'event_id': event.get('id'), 'name': event.get('session') or '',
                           'room': event.get('room_name') or '', 'starttime': event.get('starttime'),
                           'eventtype': event_type, 'decision': decision,
                           'classification_basis': classification_basis,
                           'unnamed_author_count': len(event.get('authors') or []) - len(authors)}
                if identity in by_key:
                    row = by_key[identity]
                    duplicates += 1
                    if rank[category] > rank[row['presentation_category']]:
                        row['presentation_category'] = category
                else:
                    row = {'paper_number': event.get('sourceid', ''), 'forum': forum,
                           'title': title, 'authors': authors,
                           'author_ids': [str(a.get('id', '')) for a in event['authors']
                                          if isinstance(a, dict) and str(a.get('fullname') or '').strip()],
                           'venue': event.get('sourceurl') or self.conf,
                           'presentation_category': category, 'sessions': [],
                           'decisions': [], 'event_ids': [], 'paper_urls': []}
                    rows.append(row)
                    by_key[identity] = row
                if session not in row['sessions']:
                    row['sessions'].append(session)
                for key, value in [('decisions', decision), ('event_ids', event.get('id')),
                                   ('paper_urls', requests.compat.urljoin(url, event.get('virtualsite_url') or ''))]:
                    if value not in row[key]:
                        row[key].append(value)
            if not rows:
                raise ValueError('No papers found in official feeds')
            counts = {c: sum(r['presentation_category'] == c for r in rows) for c in rank}
            for row in rows:
                row['presentation_type'] = row['presentation_category']
            self.neurips2026_rows = rows
            self.neurips2026_sources = sources
            self.neurips2026_counts = counts
            self.neurips2026_duplicate_count = duplicates
            return (True, [r['authors'] for r in rows], [r['title'] for r in rows],
                    counts['oral'], counts['spotlight'], counts['poster'])
        except Exception as exc:
            self.neurips2026_error = str(exc)
            print('NeurIPS 2026 parsing failed:', exc)
            return -1, [], [], 0, 0, 0

    def parseECVA(self, url='https://www.ecva.net/papers.php'):
        """Parse only the ECCV year in self.conf (for example ECCV2024).

        Return (normal, authors_per_paper, titles), like parseCVF.
        Missing years, failed requests and malformed records return
        (False, [], []) rather than mixing years or returning partial data.
        """
        author, title = [], []
        year_match = re.fullmatch(r'ECCV\s*(\d{4})', self.conf.strip(),
                                  flags=re.IGNORECASE)
        if not year_match:
            print('Error: ECVA requires an ECCV conference year, e.g. ECCV2024')
            return False, author, title

        print(url)
        bs = self.beautifulsoup(url)
        if bs is None:
            return False, author, title

        year = year_match.group(1)
        section = None
        for button in bs.find_all('button', {'class': 'accordion'}):
            label = ' '.join(button.get_text(' ', strip=True).split())
            if re.fullmatch(r'ECCV\s*' + year + r'\s+Papers', label,
                            flags=re.IGNORECASE):
                # Use the immediate section only; never fall through to
                # another year's accordion when the requested one is empty.
                section = button.find_next_sibling()
                break

        if section is None or 'accordion-content' not in section.get('class', []):
            print('Error: ECVA papers section was not found for ECCV' + year)
            return False, author, title

        for paper in section.find_all('dt', {'class': 'ptitle'}):
            authors_block = paper.find_next_sibling()
            ttl = ' '.join(paper.get_text(' ', strip=True).split())
            if not ttl or authors_block is None or authors_block.name != 'dd':
                print('Error: malformed ECVA paper record')
                return False, [], []
            authors_text = ' '.join(authors_block.get_text(' ', strip=True).split())
            # ECCV2018 uses "Surname, Given and Surname, Given";
            # later years use comma-separated full names with optional *.
            if year == '2018':
                authors = [re.sub(r'^([^,]+),\s*(.+)$', r'\2 \1', au.strip())
                           for au in re.split(r'\s+and\s+', authors_text)]
            else:
                authors = authors_text.split(',')
            authors = [au.strip().rstrip('*').strip() for au in authors]
            # Some ECVA2020 records contain doubled commas.
            authors = [au for au in authors if au]
            if not authors:
                print('Error: ECVA paper has an empty author')
                return False, [], []
            author.append(authors)
            title.append(ttl)

        return bool(title), author, title, 0, 0, 0

    def parseECVAnet(self, url):
        """Parse accepted ECCV papers from an ECVA virtual-site papers URL.

        The return value is intentionally identical to :meth:`parseOpenReview`:
        ``(normal, authors_per_paper, titles, numoral, numspotlight, numposter)``.
        Detailed paper data is retained in ``self.eccvanet_rows`` for callers
        that need affiliations or the original ECVA identifiers.

        ECVA virtual sites render the page with JavaScript.  The HTML contains
        the URL of a public ``*-orals-posters.json`` data file, so this method
        fetches that data file directly instead of depending on a browser.
        """
        normal = -1
        title_list, author_list = [], []
        numoral = numsl = numposter = 0
        self.eccvanet_rows = []

        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            match = re.search(
                r'start\(\s*[\"\']([^\"\']*-orals-posters\.json)[\"\']',
                response.text,
                flags=re.IGNORECASE,
            )
            if not match:
                raise RuntimeError(
                    'ECVA virtual-site data URL (*-orals-posters.json) was not found in the page'
                )

            data_url = requests.compat.urljoin(url, match.group(1))
            data_response = requests.get(data_url, timeout=120)
            data_response.raise_for_status()
            data = data_response.json()
            events = data.get('results', [])
            if not isinstance(events, list):
                raise RuntimeError('Unexpected ECVA data format: results is not a list')

            events_by_id = {str(event.get('id')): event for event in events}

            for paper in events:
                # A paper's primary record is a Poster event. Oral and
                # Spotlight records are related presentation events for it.
                if str(paper.get('eventtype', '')).strip().lower() != 'poster':
                    continue

                related_events = [
                    events_by_id.get(str(event_id), {})
                    for event_id in (paper.get('related_events_ids') or [])
                ]
                related_types = {
                    str(event.get('eventtype', '')).strip().lower()
                    for event in related_events
                }
                if 'oral' in related_types:
                    paper_category = 'oral'
                elif 'spotlight' in related_types:
                    paper_category = 'spotlight'
                else:
                    paper_category = 'poster'

                authors_info = paper.get('authors') or []
                authors = [
                    str(author.get('fullname', '')).strip()
                    for author in authors_info
                    if isinstance(author, dict) and str(author.get('fullname', '')).strip()
                ]
                title = str(paper.get('name', '')).strip()
                if not title or not authors:
                    continue

                sessions = [{
                    'name': paper.get('session', ''),
                    'starttime': paper.get('starttime', ''),
                    'room': paper.get('room_name', ''),
                }]
                sessions.extend({
                    'name': event.get('session', ''),
                    'starttime': event.get('starttime', ''),
                    'room': event.get('room_name', ''),
                } for event in related_events if event)

                title_list.append(title)
                author_list.append(authors)
                self.eccvanet_rows.append({
                    'paper_number': paper.get('id', ''),
                    'forum': paper.get('uid', paper.get('id', '')),
                    'title': title,
                    'authors': authors,
                    'author_ids': [
                        str(author.get('id', '')) for author in authors_info
                        if isinstance(author, dict)
                    ],
                    'affiliations': [
                        str(author.get('institution', '')).strip() for author in authors_info
                        if isinstance(author, dict)
                    ],
                    'venue': self.conf,
                    'presentation_type': ', '.join(sorted(related_types)) or 'poster',
                    'sessions': sessions,
                    'presentation_category': paper_category,
                    'paper_url': requests.compat.urljoin(url, paper.get('virtualsite_url', '')),
                    'paper_pdf_url': paper.get('paper_pdf_url', ''),
                })
                if paper_category == 'oral':
                    numoral += 1
                elif paper_category == 'spotlight':
                    numsl += 1
                else:
                    numposter += 1

            normal = True
            return normal, author_list, title_list, numoral, numsl, numposter

        except Exception as exc:
            print('ECVA virtual-site parsing failed:', exc)
            return normal, author_list, title_list, numoral, numsl, numposter
    
    def Gscholar(self,maxpage):
        normal = False
        name, link, aff, citation = [], [], [], []
        ourl = self.site
        option = Options()
        #option.add_argument("--headless") # headless mode
        option.add_argument('"--user-data-dir=/Users/yoshihisa.ijiri/Library/Application Support/Microsoft Edge/"')
        option.add_argument('"--profile-directory=Profile 1"')
        service = Service('./msedgedriver')

        bRet = False
        for ii in range(0,maxpage):
            #print(ii)
            fname = self.cachedir + r"/" + re.sub(r"[\:\/\.]","_",ourl) + "_" + str(ii) + ".txt"
            ftestname = self.cachedir + r"/" + re.sub(r"[\:\/\.]","_",ourl) + "_" + str(ii) + "_test.txt"
            if os.path.isfile(fname):
                with open(fname, encoding='utf-8') as f:
                    bs = BeautifulSoup(f.read(), 'html.parser')
                tmp = bs.find('button',{'class':'gs_btnPR gs_in_ib gs_btn_half gs_btn_lsb gs_btn_srt gsc_pgn_pnx'})
                url = re.sub(r'window\.location=|\'','',tmp['onclick'])
                url = re.sub(r'\\\\x3d','=',url)
                url = re.sub(r'\\\\x26','&',url)
                url = 'https://scholar.google.jp' + url
                bRet = True
            else:
                if ii == 0:
                    url = ourl 
                if bRet or ii == 0:
                    driver = webdriver.Edge(service=service, options=option) # locate appropriate webdriver in the executable-file directory
                    driver.get(url)
                    time.sleep(self.sltime)
                    bs = BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser')
                    with open(ftestname, mode='w') as f:
                        f.write(str(bs.prettify()))
                    driver.quit()
                    
                    tmp = bs.find('button',{'class':'gs_btnPR gs_in_ib gs_btn_half gs_btn_lsb gs_btn_srt gsc_pgn_pnx'})
                    url = re.sub(r'window\.location=|\'','',tmp['onclick']) # when this line outputs an error, check the ratelimit. 
                    url = re.sub(r'\\\\x3d','=',url)
                    url = re.sub(r'\\\\x26','&',url)
                    url = 'https://scholar.google.jp' + url

                    bRet = True

                    os.rename(ftestname,fname)

                else:
                    a_item = driver.find_element(By.CSS_SELECTOR, '[aria-label="次へ"]')
                    a_item.click()
                    time.sleep(self.sltime)

                    bs = BeautifulSoup(driver.page_source.encode('utf-8'), 'html.parser')
                    with open(fname, mode='w') as f:
                        f.write(str(bs.prettify()))
                    bRet = False
                    
            names = bs.find_all('h3',{'class':'gs_ai_name'})
            affs = bs.find_all('div',{'class':'gs_ai_aff'})
            cits = bs.find_all('div',{'class':'gs_ai_cby'})
            for jj in range(0,len(names)):
                name.append(re.sub(r'\n|\s\(.+?\)|\(.+?\)|\s\(.+?）|\s（.+?）|（.+?）$|\s\/.+','',names[jj].get_text().strip()))
                link.append(r'https://scholar.google.jp'+names[jj].find('a').get('href'))
                af = affs[jj].get_text().strip()
                #af = re.sub('.*Professor.*, |.*Professor.* of .+?, |.*Professor.* of |, .*Professor|\s*\(.+?\)\s*|.+? at |.*Scientist, |.*Researcher, |.*Engineering, |.*Science, |Group, |.*Robotics, |.*Vision, |, CEO|, Founder','',af).strip()
                aff.append(af)
                citation.append(int(re.sub('被引用数: ','',cits[jj].get_text())))
        
        normal = True
        return normal, name, link, aff, citation

    def GscholarInd(self, names, nmlinks):
        normal = False
        nmindcite = {}

        for ii in range(0,len(names)):
            print(f'{ii}/{len(names)}')
            nm = names[ii]
            self.url = nmlinks[ii]
            nmindcite[nm] = 0
            print(self.url)
            bs, _, _, _ = self.selenium()

            gfname = re.split(r'\s',nm)
            if len(gfname)==2:
                cname = f'{gfname[0][0]} {gfname[1]}'
            elif len(gfname)==3:
                cname = f'{gfname[0][0]}{gfname[1][0]} {gfname[2]}'

            cpart = bs.find('div',{'class':'gsc_lcl gsc_prf_pnl'})
            pubs = cpart.find_all('tr',{'class':'gsc_a_tr'})
            for pub in pubs:
                npart = pub.find('div',{'class':'gs_gray'}).get_text().strip()
                if re.match(cname,npart,flags=re.IGNORECASE):
                    tmp = pub.find('td',{'class':'gsc_a_c'}).get_text().strip()
                    try:
                        nmindcite[nm] = int(re.search('^([0-9]+)',tmp).group())
                    except:
                        print(tmp)
                    break

        normal = True
        return normal, nmindcite

    def csvwrite(self, fname, *lists):
        with open(fname, 'w', encoding = "utf_8") as file:
            writer = csv.writer(file, quoting=csv.QUOTE_NONNUMERIC)
            for items in zip(*lists):
                writer.writerow(items) 
               
